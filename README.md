# Enterprise AI Transformation Intelligence

An executive decision-intelligence environment for CHROs and business leaders, connecting workforce strategy, talent, operating performance, AI value realisation and responsible transformation.

The application uses an internally consistent synthetic enterprise dataset. Financial assumptions are generated natively in **US dollars (USD)**; they are not converted from live exchange rates or sourced from a real company.

## CHRO workspaces

1. **Executive scorecard** — workforce size, AI adoption, training, task exposure, capacity released, modelled value and AI run cost.
2. **Enterprise value realisation** — illustrative initiative-level value model connecting hiring, reskilling, HR operations, AI productivity, bench deployment and retention to distinct benefit categories, with evidence-stage guardrails.
3. **Workforce intelligence** — employee/role profile, task exposure, AI proficiency, skills demand-supply gaps and workforce transition signals.
4. **Talent acquisition** — requisition ageing, recruiter output, sourcing-to-hire funnel, AI-assisted requisitions and quality signals.
5. **HR operations** — HR service volumes, automation coverage, SLA achievement, cycle-time change and capacity released.
6. **Productivity & economics** — AI use-case portfolio, adoption, time reduction, capacity released, modelled capacity value and run cost.
7. **Adoption & governance** — user segments, training completion, risk register, human oversight and responsible AI controls.
8. **Strategic scenario planning** — adjust AI adoption, productivity realisation, capacity redeployment, reskilling participation and training investment.
9. **Workforce transformation** — model role task composition, automation and augmentation potential, role redesign pathways, reskilling cohorts, capability priorities and potential redeployment.
10. **Business & workforce planning** — inspect synthetic project economics, utilisation, delivery demand, AI productivity, capacity gaps and three-year scenarios.
11. **HR function intelligence** — map 23 HR functions, core processes, KPI definitions and source-system requirements across the complete HR operating model. Coverage labels distinguish synthetic modelled workspaces from partial proxies and function blueprints.
12. **Data architecture** — inspect and download the underlying model datasets, definitions and assumptions as CSV.
13. **Admin: usage analytics** — optional PostHog reporting for historical anonymous visitors, dashboard/workspace views, daily trends and industry selection. Requires explicit secrets configuration and admin access.

## Guided leadership interpretation

The dashboard is designed to be presented to mixed-experience executive audiences, not just analysts:
- Plain-English workspace introductions explain the purpose of each view.
- Metric help tooltips define key measures and warn against common misinterpretations.
- Chart-level commentary explains what patterns may mean and what leaders should investigate.
- The Executive scorecard generates a filter-aware, rules-based CHRO narrative with five priority signals, recommended actions, a 30–60–90 day agenda, leadership decisions and a meeting talk track.
- The CHRO narrative can be downloaded as a Markdown briefing.
- A plain-language glossary explains AI, workforce, finance and operating-model terminology.
- Scope notes distinguish workforce filters from enterprise-wide AI portfolio, risk and HR operations data.

The executive narrative is deterministic and based on the displayed planning dataset. It is not a generative-AI opinion or an actual company report.

## Enterprise planning dataset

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

All records are synthetic and do not represent real employees, actual company performance or audited financial results. Financial fields use USD-native assumptions throughout the model. The fixed random seed makes the planning environment reproducible. Use Data architecture to inspect and download the source tables.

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
4. Keep the default Python version (Community Cloud currently defaults to Python 3.12) and leave Secrets empty; the planning environment requires no credentials or external integrations.
5. Deploy. The app will receive a `*.streamlit.app` URL. Subsequent commits to `main` are automatically reflected in the deployment.

## Measurement principles

- AI task exposure is not a job-loss or redundancy forecast.
- Employee-level model records are synthetic and must never be used to make real employment decisions.
- Hours released are not automatically cash savings.
- Capacity value, cost avoided, and realised financial savings must be tracked separately.
- AI licences are not adoption. Measure active usage, frequency, proficiency, training, workflow integration and outcomes.
- AI-assisted recruiting should be evaluated for validity, fairness, explainability, human review and candidate experience.
- Internal company KPIs require validated source systems, clear denominators, owners and refresh cadence.

## Data architecture and operating boundaries

This environment intentionally requires **no live HRIS, ATS, payroll, finance, LMS, ITSM or AI-platform connections**. The organisation, workforce, workflows, hiring activity, skills, financial assumptions, adoption patterns and governance records are modelled data.

The enterprise model is designed to be internally coherent and reproducible. Use the dashboard filters and Strategic scenario planning workspace to stress-test leadership assumptions. Download the model tables and scenario assumptions from the app.

This is an interactive planning and decision-support environment—not a live operating feed, forecast, benchmark, audited business case or basis for individual employment decisions. Every metric should be interpreted alongside its assumptions, scope and limitations.

## Next product enhancements

- Replace synthetic value scenarios with a Finance-owned benefit ledger containing source evidence, baseline, attribution, full cost, approval and realised financial outcomes.
- Add a fuller multi-year investment model separating implementation cost, run cost, capacity value, cost avoidance and realised savings.
- Expand client profitability and contingent workforce economics, with more detailed project timing and skill/location matching.
- Add richer talent supply-demand and recruiter capacity scenarios.
- Add an exportable, print-ready executive board pack with visual summaries and assumption notes.

## Licence

MIT. Synthetic planning data and source code are provided for reference and adaptation; validate all calculations, currency assumptions and definitions before operational use.


## Industry-specific modelling (initial release)

The left-hand **Select industry** control switches the dashboard across four synthetic industry archetypes:

1. **IT & Business Services** — software and cloud delivery, consulting, managed services, staffing and RPO.
2. **Manufacturing** — production, plant engineering, maintenance, quality, EHS and supply chain.
3. **Retail & Consumer** — stores, merchandising, e-commerce, fulfilment, customer experience and loyalty.
4. **Healthcare** — clinical operations, nursing and allied health, diagnostics, pharmacy, patient access and revenue cycle.

The selector changes workforce role and department vocabulary, business units, AI workflow examples, people-service processes, skill priorities, risk-register language, project service lines and selected economic assumptions. The same executive workspaces remain available so leaders can compare transformation questions across sectors.

**Important:** these are synthetic industry archetypes, not industry benchmark datasets. Salaries, unit economics, automation ranges and productivity rates are illustrative calibration assumptions, not sourced market averages. Healthcare examples are administrative, operational or clinician-support scenarios and do not authorise autonomous clinical decisions. Replace assumptions with country-, subsector- and company-specific evidence before using outputs as targets or financial claims.


## Enterprise-wide HR function coverage

The HR function intelligence workspace maps 23 domains: HR strategy and governance; workforce planning; organisation design and job architecture; talent acquisition; onboarding; HR operations/shared services; payroll; total rewards; benefits and wellbeing; performance; learning and development; talent and succession; career and internal mobility; employee experience and engagement; employee relations; DEI; HR compliance and labour relations; HR technology; people analytics; offboarding; global mobility; contingent workforce; and HR business partnering/change.

Each function includes a mandate, core processes, decision KPI catalogue and required source systems. Coverage is explicitly labelled:
- **Modelled workspace:** synthetic records and calculations exist in the prototype.
- **Partial proxy:** related synthetic data exists, but it is not a complete function-level operating dataset.
- **Blueprint:** KPI and process architecture is defined; source data and integrations are still required.

This is the full function map, not a claim that every function is already instrumented with real company data. See `hr_function_catalog.py` and the downloadable coverage matrix in the app.

## Historical dashboard usage

Optional PostHog integration tracks anonymous dashboard and workspace views, with autocapture, person profiles and session replay disabled. Admin reporting is password-gated and uses a server-side PostHog Personal API Key. Configure it using [ANALYTICS_SETUP.md](ANALYTICS_SETUP.md). Historical collection begins only after configuration; prior traffic cannot be backfilled.
