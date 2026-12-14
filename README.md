# Enterprise AI Transformation Intelligence

A Streamlit prototype of an internal **CHRO-level Enterprise AI Transformation Dashboard** for a fictional IT services, IT consulting, staffing and recruitment organisation.

This is not a public AI market dashboard. It is an organisational decision-support system built around synthetic but internally coherent company data.

## CHRO workspaces

1. **Executive scorecard** — workforce size, AI adoption, training, task exposure, capacity released, modelled value and AI run cost.
2. **Workforce intelligence** — employee/role profile, task exposure, AI proficiency, skills demand-supply gaps and workforce transition signals.
3. **Talent acquisition** — requisition ageing, recruiter output, sourcing-to-hire funnel, AI-assisted requisitions and quality signals.
4. **HR operations** — HR service volumes, automation coverage, SLA achievement, cycle-time change and capacity released.
5. **Productivity & economics** — AI use-case portfolio, adoption, time reduction, capacity released, modelled capacity value and run cost.
6. **Adoption & governance** — user segments, training completion, risk register, human oversight and responsible AI controls.
7. **Scenario simulator** — adjust AI adoption, productivity realisation, capacity redeployment, reskilling participation and training investment.
8. **Workforce transformation** — model role task composition, automation and augmentation potential, role redesign pathways, reskilling cohorts, capability priorities and potential redeployment.
9. **Business & workforce planning** — inspect synthetic project economics, utilisation, delivery demand, AI productivity, capacity gaps and three-year scenarios.
10. **Data explorer** — inspect and download every synthetic source dataset as CSV.

## Guided leadership interpretation

The dashboard is designed to be presented to mixed-experience executive audiences, not just analysts:
- Plain-English workspace introductions explain the purpose of each view.
- Metric help tooltips define key measures and warn against common misinterpretations.
- Chart-level commentary explains what patterns may mean and what leaders should investigate.
- The Executive scorecard generates a filter-aware, rules-based CHRO narrative with five priority signals, recommended actions, a 30–60–90 day agenda, leadership decisions and a meeting talk track.
- The CHRO narrative can be downloaded as a Markdown briefing.
- A plain-language glossary explains AI, workforce, finance and operating-model terminology.
- Scope notes distinguish workforce filters from enterprise-wide AI portfolio, risk and HR operations data.

The executive narrative is deterministic and based on the displayed synthetic data. It is not a generative-AI opinion or an actual company report.

## Demonstration organisation and data

The app generates a reproducible synthetic organisation with:
- 1,200 employee records across technology services, IT consulting, staffing & recruitment, managed services and corporate functions.
- Job families, departments, seniority, location, employment type, tenure, compensation bands, task exposure, AI proficiency, training status and skill gaps.
- 12-month AI adoption and training trend.
- 15 AI workflow/use-case records with volume, adoption, time reduction, hours released, illustrative capacity value, cost, risk tier and human oversight.
- 180 recruitment requisitions with recruiter, status, ageing, sourcing funnel, offers, hires and AI-assistance flag.
- HR operations process volumes, SLA, automation coverage, time per case and cost per case.
- Skills demand/supply index by department.
- Synthetic role task architecture with five task categories per job title, including automation, augmentation and human-led task potential.
- AI risk register with severity, status, owner and oversight fields.
- 90 synthetic client projects with revenue, delivery cost, billable capacity, utilisation, bench, delivery demand and AI enablement.

All sample records are synthetic. They do not represent real employees, actual company performance or audited financial results. The random seed is fixed so the demo is reproducible. Use the Data Explorer to inspect and download CSVs.

## Run locally

Python 3.11 or later is recommended.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy to Streamlit Community Cloud

1. Visit https://share.streamlit.io/
2. Sign in with GitHub and authorize this repository.
3. Select repository `britto-labs/enterprise-ai-intelligence-lab`, branch `main`, and main file `app.py`.
4. Keep the default Python version (Community Cloud currently defaults to Python 3.12) and leave Secrets empty; this simulation requires no credentials or external integrations.
5. Deploy. The app will receive a `*.streamlit.app` URL. Subsequent commits to `main` are automatically reflected in the deployment.

## Measurement principles

- AI task exposure is not a job-loss or redundancy forecast.
- Employee-level demo records are synthetic and must never be used to make real employment decisions.
- Hours released are not automatically cash savings.
- Capacity value, cost avoided, and realised financial savings must be tracked separately.
- AI licences are not adoption. Measure active usage, frequency, proficiency, training, workflow integration and outcomes.
- AI-assisted recruiting should be evaluated for validity, fairness, explainability, human review and candidate experience.
- Internal company KPIs require validated source systems, clear denominators, owners and refresh cadence.

## Simulation-first design

This project intentionally requires **no live HRIS, ATS, payroll, finance, LMS, ITSM or AI-platform connections**. The organisation, people, workflows, hiring activity, skills, financial assumptions, adoption patterns and governance records are all modelled sample data.

The sample organisation is designed to be internally coherent and reproducible. Use the dashboard filters and Scenario Simulator to explore hypothetical CHRO decisions. Download the generated CSVs and scenario assumptions from the app.

The simulation is a demonstration and decision-support sandbox, not a forecast, benchmark, audited business case or basis for individual employment decisions. Every metric should be read with its assumptions and limitations.

## Next product enhancements

- Add a fuller multi-year investment model separating implementation cost, run cost, capacity value, cost avoidance and realised savings.
- Expand client profitability and contingent workforce economics, with more detailed project timing and skill/location matching.
- Add richer talent supply-demand and recruiter capacity scenarios.
- Add an exportable, print-ready executive board pack with visual summaries and assumption notes.

## Licence

MIT. Synthetic demonstration data and code are provided for prototyping; validate all calculations and definitions before operational use.
