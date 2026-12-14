from datetime import datetime, timezone
import json
from pathlib import Path
from src.pipeline import refresh_all

result = refresh_all()
report = {
    "agent": "Enterprise AI Intelligence Lab Data Agent",
    "run_at": datetime.now(timezone.utc).isoformat(),
    "mission": "Refresh registered public AI, labour and enterprise adoption datasets.",
    "result": result,
    "next_research_queue": [
        "Add OECD AI adoption and productivity indicators where API access and classifications are documented.",
        "Expand Eurostat AI-by-industry and AI-purpose datasets, retaining dimension labels.",
        "Add official India sources (MOSPI, MeitY, NASSCOM publications) with clear reuse terms.",
        "Add staffing and recruitment industry survey sources, tagging survey universe and sponsorship."
    ]
}
Path("data/agent_last_run.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
