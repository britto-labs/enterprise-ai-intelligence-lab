# Dashboard usage analytics setup

## What is tracked

The optional PostHog integration records only:
- `dashboard_view`: one anonymous dashboard visit per browser and industry per 30 minutes.
- `workspace_view`: one workspace view per browser, industry and workspace per 60 seconds.

Event properties are limited to the selected industry and workspace. Autocapture, person profiles and session replay are disabled. The integration does not intentionally collect names, email addresses, employee records, HR case content, search text or financial data.

Counts are anonymous browser-level estimates. Clearing browser storage, blocking analytics, privacy extensions, consent settings, shared devices and multiple browsers affect visitor counts. This is not identity-level attendance tracking. Existing visits cannot be backfilled: collection starts after configuration.

## 1. Create a PostHog project

1. Create a project in PostHog Cloud (choose the data region appropriate to your organisation).
2. Copy the project API key (usually starts with `phc_`).
3. Find the numeric project ID in project settings.
4. Create a server-side Personal API Key with the minimum permission needed to query this project. Keep this key private.

## 2. Configure Streamlit secrets

In Streamlit Community Cloud, open the app's **Settings → Secrets** and add:

```toml
[posthog]
project_api_key = "phc_REPLACE_WITH_PROJECT_KEY"
personal_api_key = "phx_REPLACE_WITH_SERVER_SIDE_PERSONAL_KEY"
project_id = "REPLACE_WITH_NUMERIC_PROJECT_ID"
host = "https://us.i.posthog.com"

[admin]
password = "REPLACE_WITH_A_LONG_UNIQUE_ADMIN_PASSWORD"
```

For an EU PostHog project, use the EU host shown by PostHog instead of the US host. Never commit these values to GitHub or place the personal API key in client-side code. Rotate the personal API key if it is exposed.

## 3. View the report

After saving secrets and allowing the app to restart:
1. Open **Admin: usage analytics** in the left navigation.
2. Enter the admin password.
3. Select 7, 30, 90 or 365 days.
4. Review dashboard views, anonymous unique visitors, workspace views, daily trend, workspace popularity and industry distribution.

The admin password is a shared application-level gate, not enterprise SSO. For a production deployment, restrict access at the identity-provider / reverse-proxy layer or implement authenticated admin roles before exposing sensitive analytics.

## 4. Privacy and governance checklist

- Confirm your organisation's privacy notice and lawful basis before enabling analytics.
- Confirm PostHog region, retention, subprocessors and data-processing terms.
- Do not add user email, employee ID, IP address, HR data or free-text properties to events.
- Keep session replay and autocapture disabled unless separately assessed and approved.
- Restrict PostHog project and personal API key access; rotate keys periodically.
- Treat unique visitors as anonymous browser identifiers, not verified people.
- Establish a retention period and review access to the admin report.

## Troubleshooting

- **No events:** check the project key, host, browser network restrictions and PostHog project.
- **Admin report unavailable:** verify project ID, personal API key permissions and matching US/EU host.
- **Counts seem low:** browser blockers, private browsing, storage clearing and consent settings can suppress events.
- **No historical data before setup:** expected; the integration cannot reconstruct prior visits.
