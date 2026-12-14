import json
from datetime import datetime, timezone
from pathlib import Path
import itertools

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

AI_JOBS_URL = "https://aijobsobservatory.com/data/ai-jobs-countries.json"
EUROSTAT_URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_eb_ain2?lang=en&geo=DE&geo=FR&geo=IT&geo=ES&geo=NL&geo=SE&geo=IE&geo=PL&geo=FI&geo=DK&geo=BE&geo=AT&geo=PT&geo=CZ&geo=EE&geo=EL&geo=HU&geo=RO&geo=SI&geo=SK&geo=HR&geo=BG&geo=CY&geo=LU&geo=LT&geo=LV&geo=MT&geo=NO&geo=IS&geo=CH&geo=TR&indic_is=E_AI_TANY&unit=PC_ENT&time=2025&time=2024&time=2023"
TIMEOUT = 45
WORLD_BANK_INDICATORS = {
    "SL.TLF.TOTL.IN": "Labour force, total",
    "NY.GDP.PCAP.CD": "GDP per capita, current US$",
    "IT.NET.USER.ZS": "Individuals using the Internet (% of population)",
    "SL.SRV.EMPL.ZS": "Employment in services (% of total employment)",
    "SL.UEM.TOTL.ZS": "Unemployment, total (% of labour force)",
    "TX.VAL.ICTG.ZS.UN": "ICT goods exports (% of total goods exports)",
}

def _log(source, url, status, rows=None, note=""):
    path = DATA / "source_log.csv"
    row = pd.DataFrame([{
        "source": source, "url": url, "status": status, "rows": rows,
        "retrieved_at": datetime.now(timezone.utc).isoformat(), "note": note
    }])
    if path.exists():
        row = pd.concat([pd.read_csv(path), row], ignore_index=True)
    row.to_csv(path, index=False)

def refresh_ai_jobs():
    r = requests.get(AI_JOBS_URL, timeout=TIMEOUT, headers={"User-Agent":"Enterprise-AI-Intelligence-Lab/0.1"})
    r.raise_for_status()
    payload = r.json()
    rows = payload.get("countries", [])
    if not rows:
        raise ValueError("AI Jobs Observatory response contained no countries.")
    df = pd.DataFrame(rows)
    df.to_csv(DATA / "ai_jobs_countries.csv", index=False)
    meta = {
        "publisher": payload.get("name"),
        "source": payload.get("source"),
        "updated": payload.get("updated"),
        "sources": payload.get("sources", []),
        "fields": payload.get("fields", []),
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "license": "CC BY 4.0"
    }
    (DATA / "ai_jobs_metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    _log("AI Jobs Observatory", AI_JOBS_URL, "success", len(df), f"Publisher updated: {meta['updated']}")
    return len(df)

def _flatten_jsonstat(payload):
    ids = payload.get("id", [])
    sizes = payload.get("size", [])
    dims = payload.get("dimension", {})
    values = payload.get("value", {})
    if not ids or not sizes or not dims:
        raise ValueError("Unexpected Eurostat JSON-stat structure.")
    categories = []
    for dim_id, size in zip(ids, sizes):
        cat = dims[dim_id]["category"]["index"]
        if isinstance(cat, dict):
            ordered = sorted(cat.items(), key=lambda kv: kv[1])
            categories.append([k for k, _ in ordered])
        else:
            categories.append(list(cat))
    rows = []
    for flat_idx, coords in enumerate(itertools.product(*[range(s) for s in sizes])):
        key = ".".join(str(x) for x in coords)
        value = values.get(key) if isinstance(values, dict) else (values[flat_idx] if flat_idx < len(values) else None)
        row = {ids[i]: categories[i][coords[i]] for i in range(len(ids))}
        row["value"] = value
        if value is not None:
            rows.append(row)
    return pd.DataFrame(rows)

def refresh_eurostat():
    r = requests.get(EUROSTAT_URL, timeout=TIMEOUT, headers={"User-Agent":"Enterprise-AI-Intelligence-Lab/0.1"})
    r.raise_for_status()
    df = _flatten_jsonstat(r.json())
    if df.empty:
        raise ValueError("Eurostat response returned no non-null observations; review dataset dimensions.")
    df.to_csv(DATA / "eurostat_ai_adoption.csv", index=False)
    _log("Eurostat isoc_eb_ain2", EUROSTAT_URL, "success", len(df), "AI use by NACE activity; verify returned dimensions in Data Explorer.")
    return len(df)

def refresh_world_bank():
    frames = []
    for code, label in WORLD_BANK_INDICATORS.items():
        url = f"https://api.worldbank.org/v2/country/all/indicator/{code}"
        r = requests.get(url, params={"format":"json", "per_page":20000, "date":"2000:2025"}, timeout=TIMEOUT,
                         headers={"User-Agent":"Enterprise-AI-Intelligence-Lab/0.1"})
        r.raise_for_status()
        payload = r.json()
        if not isinstance(payload, list) or len(payload) < 2 or not payload[1]:
            continue
        df = pd.DataFrame(payload[1])
        if df.empty:
            continue
        df["indicator_code"] = code
        df["indicator_label"] = label
        frames.append(df[["countryiso3code","country","date","indicator_code","indicator_label","value"]])
    if not frames:
        raise ValueError("World Bank API returned no observations.")
    out = pd.concat(frames, ignore_index=True)
    out.to_csv(DATA / "world_bank_indicators.csv", index=False)
    _log("World Bank WDI", "https://api.worldbank.org/v2/", "success", len(out), f"{len(WORLD_BANK_INDICATORS)} indicator series; 2000–2025 requested.")
    return len(out)

def refresh_all():
    result = {"success": 0, "failed": 0, "details": []}
    for name, fn in [("AI Jobs Observatory", refresh_ai_jobs), ("Eurostat", refresh_eurostat), ("World Bank WDI", refresh_world_bank)]:
        try:
            n = fn()
            result["success"] += 1
            result["details"].append({"source": name, "status": "success", "rows": n})
        except Exception as e:
            _log(name, AI_JOBS_URL if name == "AI Jobs Observatory" else EUROSTAT_URL, "failed", None, str(e))
            result["failed"] += 1
            result["details"].append({"source": name, "status": "failed", "error": str(e)})
    return result

def load_country_data():
    p = DATA / "ai_jobs_countries.csv"
    return pd.read_csv(p) if p.exists() else pd.DataFrame()

def load_eurostat_data():
    p = DATA / "eurostat_ai_adoption.csv"
    return pd.read_csv(p) if p.exists() else pd.DataFrame()

def load_world_bank_data():
    p = DATA / "world_bank_indicators.csv"
    return pd.read_csv(p) if p.exists() else pd.DataFrame()

def load_source_log():
    p = DATA / "source_log.csv"
    return pd.read_csv(p) if p.exists() else pd.DataFrame()
