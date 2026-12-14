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
7. **Data explorer** — inspect and download every synthetic source dataset as CSV.

## Demonstration organisation and data

The app generates a reproducible synthetic organisation with:
- 1,200 employee records across technology services, IT consulting, staffing & recruitment, managed services and corporate functions.
- Job families, departments, seniority, location, employment type, tenure, compensation bands, task exposure, AI proficiency, training status and skill gaps.
- 12-month AI adoption and training trend.
- 15 AI workflow/use-case records with volume, adoption, time reduction, hours released, illustrative capacity value, cost, risk tier and human oversight.
- 180 recruitment requisitions with recruiter, status, ageing, sourcing funnel, offers, hires and AI-assistance flag.
- HR operations process volumes, SLA, automation coverage, time per case and cost per case.
- Skills demand/supply index by department.
- AI risk register with severity, status, owner and oversight fields.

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
4. Deploy.

## Measurement principles

- AI task exposure is not a job-loss or redundancy forecast.
- Employee-level demo records are synthetic and must never be used to make real employment decisions.
- Hours released are not automatically cash savings.
- Capacity value, cost avoided, and realised financial savings must be tracked separately.
- AI licences are not adoption. Measure active usage, frequency, proficiency, training, workflow integration and outcomes.
- AI-assisted recruiting should be evaluated for validity, fairness, explainability, human review and candidate experience.
- Internal company KPIs require validated source systems, clear denominators, owners and refresh cadence.

## Production data integration roadmap

Replace synthetic datasets with governed extracts from:
- HRIS / HCM: employee, organisation, job, grade, location, manager, compensation and movement.
- ATS / CRM: requisitions, candidates, stages, recruiter activity, placements and client accounts.
- PSA / ERP / project systems: project allocation, utilisation, delivery margin, revenue and time entry.
- Finance: AI licences, implementation costs, vendor costs, verified savings and cost avoidance.
- ITSM / HR case management: ticket volume, category, resolution time, SLA and self-service deflection.
- LMS / skills platform: learning enrolment, completion, assessment, proficiency and skill inventory.
- AI platforms: eligible users, active users, frequency, approved tools, workflow usage and audit logs.
- Governance register: use-case owner, purpose, data classification, risk assessment, approval, human oversight and monitoring evidence.

Production integration should use pseudonymous employee keys, role-based access, data minimisation, retention controls and a documented metric dictionary.

## Licence

MIT. Synthetic demonstration data and code are provided for prototyping; validate all calculations and definitions before operational use.
