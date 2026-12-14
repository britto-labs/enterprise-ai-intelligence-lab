"""Privacy-conscious PostHog instrumentation and server-side admin queries."""
from __future__ import annotations
import json
import urllib.request
import urllib.error
import streamlit as st
import streamlit.components.v1 as components

def _settings():
    try:
        cfg = st.secrets.get("posthog", {})
        return {
            "project_api_key": str(cfg.get("project_api_key", "")).strip(),
            "personal_api_key": str(cfg.get("personal_api_key", "")).strip(),
            "project_id": str(cfg.get("project_id", "")).strip(),
            "host": str(cfg.get("host", "https://us.i.posthog.com")).strip().rstrip("/"),
        }
    except Exception:
        return {"project_api_key":"","personal_api_key":"","project_id":"","host":"https://us.i.posthog.com"}

def track_dashboard_usage(industry: str, workspace: str):
    """Capture only anonymous product-usage context; never pass HR/business records."""
    cfg = _settings()
    if not cfg["project_api_key"]:
        return
    payload = {
        "api_key": cfg["project_api_key"],
        "host": cfg["host"],
        "industry": industry,
        "workspace": workspace,
    }
    # The anonymous distinct ID and PostHog session are maintained client-side.
    # Autocapture and session replay are explicitly disabled.
    html = """
    <div id="ph-usage-sentinel" style="display:none"></div>
    <script>
    (function(p) {
      var key = p.api_key, host = p.host;
      if (!key || !window.posthog) {
        var s = document.createElement('script');
        s.src = 'https://cdn.jsdelivr.net/npm/posthog-js@1/dist/array.js';
        s.onload = init; document.head.appendChild(s);
      } else { init(); }
      function init() {
        if (!window.posthog || window.__enterpriseUsageInitialised) return;
        window.__enterpriseUsageInitialised = true;
        window.posthog.init(key, {
          api_host: host, autocapture: false, capture_pageview: false,
          disable_session_recording: true, person_profiles: 'never',
          persistence: 'localStorage'
        });
        var now = Date.now();
        var dashKey = 'eai-dashboard:' + p.industry;
        var dashLast = Number(localStorage.getItem(dashKey) || 0);
        if (now - dashLast > 1800000) {
          window.posthog.capture('dashboard_view', { industry: p.industry });
          localStorage.setItem(dashKey, String(now));
        }
        var wsKey = 'eai-workspace:' + p.industry + ':' + p.workspace;
        var wsLast = Number(localStorage.getItem(wsKey) || 0);
        if (now - wsLast > 60000) {
          window.posthog.capture('workspace_view', {
            industry: p.industry, workspace: p.workspace
          });
          localStorage.setItem(wsKey, String(now));
        }
      }
    })(__PAYLOAD__);
    </script>
    """
    html = html.replace("__PAYLOAD__", json.dumps(payload))
    components.html(html, height=0, width=0)

def _hogql(cfg, sql: str):
    url = f'{cfg["host"]}/api/projects/{cfg["project_id"]}/query/'
    body = json.dumps({"query":{"kind":"HogQLQuery","query":sql}}).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers={
        "Authorization": f'Bearer {cfg["personal_api_key"]}',
        "Content-Type":"application/json",
    }, method="POST")
    with urllib.request.urlopen(req, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))

def get_usage_summary(days: int = 30):
    cfg = _settings()
    if not all([cfg["personal_api_key"], cfg["project_id"], cfg["host"]]):
        return None, "Add PostHog personal_api_key and project_id to Streamlit secrets to enable the admin report."
    try:
        summary = _hogql(cfg, f"""
            SELECT
              countIf(event = 'dashboard_view') AS dashboard_views,
              uniqIf(distinct_id, event = 'dashboard_view') AS unique_visitors,
              countIf(event = 'workspace_view') AS workspace_views
            FROM events
            WHERE timestamp >= now() - INTERVAL {int(days)} DAY
        """)
        daily = _hogql(cfg, f"""
            SELECT toDate(timestamp) AS day,
              countIf(event = 'dashboard_view') AS views,
              uniqIf(distinct_id, event = 'dashboard_view') AS visitors
            FROM events
            WHERE timestamp >= now() - INTERVAL {int(days)} DAY
              AND event = 'dashboard_view'
            GROUP BY day ORDER BY day
        """)
        workspace = _hogql(cfg, f"""
            SELECT properties.workspace AS workspace, count() AS views
            FROM events
            WHERE timestamp >= now() - INTERVAL {int(days)} DAY
              AND event = 'workspace_view'
            GROUP BY workspace ORDER BY views DESC
        """)
        industry = _hogql(cfg, f"""
            SELECT properties.industry AS industry, count() AS views
            FROM events
            WHERE timestamp >= now() - INTERVAL {int(days)} DAY
              AND event = 'dashboard_view'
            GROUP BY industry ORDER BY views DESC
        """)
        return {
            "summary": summary.get("results", []),
            "daily": daily.get("results", []),
            "workspace": workspace.get("results", []),
            "industry": industry.get("results", []),
        }, None
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError, KeyError) as exc:
        return None, f"PostHog could not return analytics. Check the project ID, personal API key, host and API permissions. Details: {exc}"
