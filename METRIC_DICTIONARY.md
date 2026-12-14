# CHRO Dashboard Metric Dictionary

All values in the current prototype are calculated from synthetic demonstration data. These definitions are proposed starting points; the organisation must approve its own metric policy before production use.

| Metric | Prototype definition | Production source | Guardrail |
|---|---|---|---|
| Headcount | Count of employee IDs in the selected population | HRIS | Define treatment of leave, contractors, interns and contingent workers. |
| Active AI users | Power users + regular users divided by employees in scope | AI platform telemetry + HRIS identity map | A licence assigned is not an active user. Define active window and eligible population. |
| Training completion | Employees with training status Completed divided by employees in scope | LMS + HRIS | Report mandatory vs optional curricula and assessment pass rate separately. |
| AI task exposure | Synthetic task-exposure score aggregated across employees | Task inventory, job architecture, work sampling and manager validation | Not a probability of job loss. Do not use as an individual employment decision score. |
| AI proficiency | Mean self/assessed proficiency score on a 1–5 scale | Skills assessment / LMS | Prefer demonstrated assessments over self-report alone. |
| Skill gap index | Demand index minus supply index, floored at zero | Skills taxonomy, project demand, workforce skill inventory | Validate taxonomy, proficiency levels and time horizon. |
| Requisition ageing | Current age in days for each requisition | ATS | Separate calendar vs business days; segment by role family and geography. |
| Screen-to-interview | Interviews divided by screened candidates | ATS | Use consistent candidate-stage definitions and cohort windows. |
| Recruiter productivity | Hires or placements per recruiter per period | ATS / CRM | Adjust for role complexity, client mix, seniority and hiring market. |
| HR SLA achievement | Cases meeting SLA divided by cases closed in period | HR case management | Define pause rules, reopen handling and priority tiers. |
| Automation coverage | AI-enabled cases / eligible cases | Workflow telemetry | Distinguish assisted, partially automated and fully automated work. |
| Hours released | Comparable baseline effort less current effort, multiplied by eligible volume and measured adoption | Time study, process mining, workflow telemetry | Must be measured against comparable output and quality. |
| Capacity value | Hours released multiplied by an approved loaded hourly rate | Finance + workforce planning | Represents modelled capacity value, not cash savings. |
| Cost avoided | Verified spend that would otherwise have occurred | Finance | Requires counterfactual, evidence and finance sign-off. |
| Realised savings | Actual reduction in booked or run-rate expense attributable to the intervention | Finance / GL / vendor invoices | Do not count redeployed capacity as cash savings. |
| AI portfolio cost | Licences + implementation + integration + support + inference / usage costs | Finance, procurement, vendor billing | Include one-time and recurring costs separately. |
| ROI | (Finance-validated attributable benefit − total AI cost) / total AI cost | Finance | Only calculate when benefits, attribution and full costs are validated. |
| Risk severity | Risk rating assigned by accountable governance owner | AI risk register | Use documented rating criteria and review cadence. |
| Human oversight | Whether a defined human review / override is in place | AI system inventory and SOPs | Specify who reviews, what they check and when override is mandatory. |

## Important distinctions

1. **Exposure vs displacement:** exposure indicates that tasks may be affected by AI. Displacement is an observed workforce outcome and requires separate evidence.
2. **Time saved vs capacity released:** saved time is only capacity released when output, quality and demand are comparable and the organisation can redeploy that capacity.
3. **Capacity value vs cash savings:** capacity value is an economic estimate. Cash savings require an actual expense reduction or an evidenced avoided cost.
4. **Adoption vs access:** access or licence allocation does not demonstrate meaningful usage or business impact.
5. **AI-assisted hiring vs hiring quality:** faster screening must not be treated as better hiring without quality, fairness, candidate experience and adverse-impact checks.

## Production data grain

Use stable pseudonymous keys and a documented data contract:
- Employee snapshot: one row per employee per snapshot date.
- Organisation hierarchy: one row per manager-reporting relationship per effective date.
- Skills: one row per employee-skill-proficiency observation.
- Requisition: one row per requisition, with stage events retained separately.
- HR service: one row per case, with timestamped status history.
- AI use case: one row per registered use case, with versioned controls and owners.
- AI telemetry: one row per user-workflow-period, aggregated where possible.
- Finance benefit: one row per validated benefit with evidence, owner and approval.
- Risk: one row per risk assessment/version, not an overwritten current-state record.


## Workforce transformation and business planning metrics

| Metric | Definition | Interpretation guardrail |
|---|---|---|
| Role task automation potential | Mean synthetic automation potential across the role's five task categories | Not observed automation, role elimination or job-loss probability |
| Role task augmentation potential | Mean synthetic share of tasks expected to be supported by AI | Does not imply autonomous execution |
| Human-led task share | Mean synthetic task share retained for human judgement, interaction or accountability | Not a statement that other work has no human accountability |
| Transition intensity | 65% automation potential + 35% augmentation potential | Sorting aid for role review, not a workforce action score |
| Reskilling cohort | Employees in roles above selected task-exposure threshold × participation assumption | Aggregate scenario cohort, not named employee selection |
| Project gross margin | (Monthly project revenue − monthly delivery cost) / monthly project revenue | Synthetic project economics; not audited margin |
| Delivery utilisation | Billable FTE-weighted average project utilisation | Depends on the synthetic project population |
| Bench FTE | Billable headcount × (1 − utilisation) for each synthetic project | Approximate available capacity, not necessarily deployable |
| Delivery demand FTE | Synthetic project-level estimated delivery requirement | Not a demand forecast |
| Modelled productivity capacity | Delivery demand FTE × productivity improvement × realisation assumption | Capacity estimate, not cash savings |
| Redeployed capacity | Modelled productivity capacity × redeployment assumption | Requires suitable work, skills and demand |
| Indicative capacity requirement | (Delivery demand − redeployed capacity) × (1 + capacity buffer) | Simplified planning output, not a hiring approval |
| Indicative capacity gap | Maximum of zero and capacity requirement less billable supply plus bench | Does not include skill mix, attrition or ramp time |
| Indicative capacity surplus | Maximum of zero and available supply less capacity requirement | Not a redundancy recommendation |
