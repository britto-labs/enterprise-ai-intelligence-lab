# Simulation assumptions and fictional company profile

## Purpose

This is a fictional company model built to demonstrate how an executive team and CHRO can inspect the organisational consequences of AI adoption. It is not a real employer, a forecast, an industry benchmark or an audited business case.

## Fictional organisation

- Workforce: 1,200 synthetic employee records.
- Operating model: India-based IT services, consulting, staffing and recruitment provider.
- Business units: Technology Services; IT Consulting; Staffing & Recruitment; Managed Services; Corporate Functions.
- Locations represented: Bengaluru, Hyderabad, Pune, Chennai, Gurugram, Noida, Mumbai and Kochi.
- Workforce mix: permanent and contract employees.
- Job architecture: six broad seniority levels, with department-specific job titles.
- People attributes: tenure, compensation, manager reference, performance rating, AI task exposure, AI proficiency, training status, usage segment and one critical skill-gap field.

## Simulated operating datasets

| Dataset | Grain | Coverage |
|---|---|---|
| Employees | One row per synthetic employee | 1,200 employees |
| AI adoption trend | One row per month | 12 months |
| AI use cases | One row per workflow | 15 use cases |
| Recruitment | One row per requisition | 180 requisitions |
| HR operations | One row per process | 8 processes |
| Skills gap | One row per department and skill | 12 skills per department |
| AI risk register | One row per risk | 10 illustrative risks |

## Modelling rules

1. A fixed random seed makes the synthetic records reproducible.
2. Values are designed to be plausible for a demonstration; they are not claimed to match any actual company.
3. The task-exposure field is an illustrative role/task exposure index. It is not an individual redundancy score or probability of job loss.
4. AI use-case time savings are multiplied by adoption to estimate hours released. The Scenario Simulator applies additional realisation and redeployment assumptions.
5. Capacity value is a modelled economic estimate based on synthetic compensation. It is not cash savings.
6. Reskilling cohort size is calculated from the selected population with task exposure of 70% or higher and the chosen participation assumption.
7. Recruitment funnel measures use generated requisition-level counts. They should not be interpreted as actual candidate-level conversion rates.
8. Governance risks and control states are illustrative and do not represent a completed legal or security assessment.

## Scenario Simulator formulas

Let:
- (H_{100}) = gross monthly hours released at 100% adoption, estimated by scaling the use-case portfolio by its average current adoption.
- (A) = target active adoption percentage.
- (P) = productivity-saving realisation percentage.
- (R) = capacity redeployment percentage.
- (N) = number of employees in the selected population with task exposure at or above 70%.
- (S) = reskilling participation percentage.
- (C) = training investment per employee.

Then:
- Scenario hours released = (H_{100} \times A \times P)
- Redeployed hours = Scenario hours released \(\times R\)
- FTE-equivalent capacity = Redeployed hours / 160 hours per month
- Reskilling cohort = (N \times S)
- Reskilling investment = Reskilling cohort \(\times C)

The simulator presents FTE-equivalent capacity as redeployable capacity, not a workforce reduction recommendation. The planning horizon is a planning label; the current calculations are annualised / monthly run-rate estimates, not a full multi-year discounted cash-flow model.

## Interpretation guardrails

- Do not use synthetic employee rows for real employment, compensation, performance, promotion or termination decisions.
- Do not call capacity value realised savings.
- Do not assume a higher AI adoption percentage automatically means better outcomes.
- Any real business case would require validated baseline measures, comparable output and quality, finance review, human oversight and accountable risk ownership.


## Workforce transformation engine

The role task architecture is synthetic and generated for each distinct job title using a shared five-task library:
- Research and information synthesis
- Routine documentation and reporting
- Analysis and decision support
- Stakeholder communication
- Judgement, escalation and accountability

Each task is assigned illustrative automation potential, AI augmentation potential and a human-led share. These are modelled task pathway proportions, not observed time studies. Role-level metrics aggregate task estimates and the synthetic employee population in that role.

The Workforce Transformation workspace groups roles into planning pathways:
- **Redesign + reskill:** higher task exposure; review task allocation and build adjacent capabilities.
- **Augment + build skills:** meaningful AI assistance potential; redesign workflows and improve AI proficiency.
- **Human-led + AI enablement:** preserve human judgement/accountability while using AI for bounded support.

The scenario controls estimate role-level transition cohort size, reskilling participation and potential redeployment. They do not identify individuals, forecast layoffs, or recommend employment actions. Validate role task maps with role owners and employees before treating them as an operating model.


## Business and workforce planning assumptions

The planning workspace adds 90 synthetic project records. Each project includes a business unit, client segment, service line, monthly revenue, monthly delivery cost, billable headcount, utilisation, bench FTE, delivery demand FTE, AI enablement and a project-health label.

The scenario model applies the selected annual revenue growth rate as a proxy for delivery-demand growth. It estimates productivity capacity as delivery demand multiplied by the productivity improvement and realisation assumptions. Redeployed capacity is the productivity capacity multiplied by the redeployment assumption. An additional capacity buffer is then applied to the net capacity requirement.

Available supply is approximated as billable headcount plus modelled bench FTE. The output shows indicative capacity gaps or surpluses. It does not yet model role/skill mix, attrition, project start and end dates, pricing changes, contract terms, hiring ramp time, geographic constraints, or cash savings. The scenario comparison is an illustrative set of Base, Moderate AI and Accelerated AI assumptions, not a prediction.


## Enterprise value realisation assumptions

The Enterprise value realisation workspace provides a synthetic scenario portfolio for six people-related initiatives: critical-role hiring acceleration, targeted reskilling and internal deployment, HR service redesign, AI-enabled workflow productivity, bench-to-billable deployment and critical talent retention.

All initiative values are generated from explicit scenario controls and the synthetic source tables. The value-realisation percentage is a scenario haircut; it is not a measured realisation rate. Vacancy contribution per day, annual contribution per reskilled employee, HR loaded hourly cost and retention replacement-cost factor are illustrative assumptions.

Benefit types remain separate:
- Revenue protection is not necessarily incremental recognised revenue.
- Redeployed capacity and AI/HR hours released are non-cash capacity value.
- Bench deployment is incremental gross profit potential only if suitable demand exists and is actually delivered.
- Retention is cost-avoidance potential, not cash savings unless a real replacement expense is avoided.
- Implementation and run costs shown in the scenario do not constitute a complete total-cost-of-ownership model.

The scenario outputs are not additive where initiatives overlap. For example, reskilling deployment and bench utilisation may describe the same capacity. A production implementation must add unique benefit IDs, initiative ownership, baseline periods, counterfactual methods, evidence references, full costs, Finance approvals and actuals.


## Industry archetype assumptions

The first release offers four industry contexts. A deterministic seed makes each industry selection reproducible. Industry profiles alter vocabulary and composition of departments, roles, business units, AI workflows, operational processes, skills, risk examples and service lines. They also apply illustrative multipliers to salary, AI task exposure and delivery cost, plus ranges for case cost, automation coverage and capacity-value rates.

These parameters demonstrate how the same executive framework can be translated into industry language and different operating economics. They are not sourced industry benchmarks and must not be represented as average salaries, automation rates, cost per case, productivity rates or typical margins. Calibrate to a named geography, subsector, company size, workforce mix and validated source data before external comparison.

Healthcare use cases are framed as administrative, operational or clinician-support applications. Human clinical accountability, patient safety, privacy, regulatory requirements and validation remain mandatory.
