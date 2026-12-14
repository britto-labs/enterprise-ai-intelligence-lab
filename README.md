# Enterprise AI Intelligence Lab

An open-source Streamlit intelligence dashboard for measuring enterprise AI adoption, automation, productivity, workforce impact, readiness and economics—with an initial focus on IT services, IT consulting, staffing and recruitment.

## Included workspaces

- Executive overview and KPI framework
- Global AI landscape
- Industry intelligence
- Workforce and enterprise readiness
- Automation and AI economics
- Data explorer and source monitor

## Run locally

Python 3.11 or later is recommended.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app uses public datasets and attempts ingestion on first run when local snapshots are absent. Use the refresh controls to update data. Network access is required.

## Deploy to Streamlit Community Cloud

1. Visit https://share.streamlit.io/
2. Sign in with GitHub and authorize this repository.
3. Select repository `britto-labs/enterprise-ai-intelligence-lab`, branch `main`, and main file `app.py`.
4. Deploy. No secrets are required for the public-data starter configuration.

## Public data sources

- AI Jobs Observatory: https://aijobsobservatory.com/data/ai-jobs-countries.json
- Eurostat API: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/
- World Bank Indicators API: https://api.worldbank.org/v2/

Source coverage, update frequency and availability can change. Failed refreshes must not be mistaken for current data.

## Scheduled refresh

The GitHub Actions workflow at `.github/workflows/refresh-data.yml` is configured for weekly refresh and manual dispatch. Enable GitHub Actions in repository settings.

## Interpretation guardrails

- AI exposure is not a job-loss forecast.
- Time saved is not automatically cash saved. Track capacity released separately from realized cost reduction or revenue gain.
- Public benchmarks are not company performance. Internal KPIs require validated company inputs.
- Check units, denominators, time periods, coverage and source freshness before executive use.

## Limitations

This is a starter intelligence platform, not a production-grade enterprise measurement system. Public datasets provide external context; they cannot reveal a company's internal adoption, utilization, productivity or financial outcomes.

## License

MIT. Public datasets remain subject to their respective source licenses and terms.
