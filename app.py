from __future__ import annotations
from datetime import date
import random
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from industry_profiles import INDUSTRY_PROFILES, apply_industry_profile
from hr_function_catalog import HR_FUNCTIONS
from usage_analytics import track_dashboard_usage, get_usage_summary
import hmac

st.set_page_config(page_title="Enterprise AI Transformation Intelligence | Executive Workforce Office", page_icon="🧠", layout="wide")

# Executive visual system: restrained, accessible colour with no external assets.
st.markdown("""
<style>
:root {
  --ink: #23344d;
  --muted: #64758b;
  --navy: #294767;
  --blue: #527fa8;
  --teal: #398f8a;
  --green: #6b987c;
  --amber: #bd9150;
  --plum: #8878a6;
  --line: #e2e9ef;
}
.stApp { background: linear-gradient(180deg, #f3f7fb 0%, #fbfcfe 260px, #f7f9fc 100%); color: var(--ink); }
[data-testid="stHeader"] { background: rgba(243,247,251,.94); }
h1, h2, h3 { color: var(--navy); letter-spacing: -0.025em; }
h1 {
  background: linear-gradient(105deg, #e4eef6 0%, #e2f0ed 55%, #f4eee3 100%);
  border: 1px solid #dce7ec; border-radius: 15px; padding: 20px 24px;
  box-shadow: 0 3px 12px rgba(35,52,77,.045);
}
h2 { border-left: 4px solid #6e9eaa; padding-left: 11px; margin-top: 1.1rem; }
h3 { color: #456783; }
[data-testid="stSidebar"] { background: linear-gradient(180deg, #eaf1f7 0%, #f1f5f8 100%); border-right: 1px solid var(--line); }
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 { color: var(--navy); }
[data-testid="stSidebar"] [data-testid="stRadio"] label { border-radius: 8px; padding: 4px 7px; }
[data-testid="stMetric"] {
  background: linear-gradient(145deg, #ffffff 0%, #f0f5f9 100%);
  border: 1px solid #e0e8ef; border-left: 4px solid var(--teal);
  border-radius: 12px; padding: 14px 15px 12px 15px;
  box-shadow: 0 3px 10px rgba(32,48,71,.055); min-height: 112px;
  transition: transform .15s ease, box-shadow .15s ease;
}
[data-testid="stHorizontalBlock"] > [data-testid="column"]:nth-child(4n+1) [data-testid="stMetric"] { border-left-color: #527fa8; background: linear-gradient(145deg,#fff,#edf3f9); }
[data-testid="stHorizontalBlock"] > [data-testid="column"]:nth-child(4n+2) [data-testid="stMetric"] { border-left-color: #398f8a; background: linear-gradient(145deg,#fff,#edf7f5); }
[data-testid="stHorizontalBlock"] > [data-testid="column"]:nth-child(4n+3) [data-testid="stMetric"] { border-left-color: #6b987c; background: linear-gradient(145deg,#fff,#f0f6f0); }
[data-testid="stHorizontalBlock"] > [data-testid="column"]:nth-child(4n) [data-testid="stMetric"] { border-left-color: #bd9150; background: linear-gradient(145deg,#fff,#faf5ec); }
[data-testid="stMetricLabel"] p { color: #52657b; font-weight: 650; }
[data-testid="stMetricValue"] { color: #203047; font-weight: 750; }
[data-testid="stAlert"] { border-radius: 12px; border-left-width: 4px; }
[data-testid="stExpander"] { border: 1px solid var(--line); border-radius: 10px; background: rgba(255,255,255,.92); }
[data-testid="stPlotlyChart"] { background: #fff; border: 1px solid #e3eaf0; border-radius: 13px; padding: 7px; box-shadow: 0 3px 12px rgba(32,48,71,.045); }
[data-testid="stDataFrame"] { border: 1px solid #e2e9ef; border-radius: 10px; overflow: hidden; }
hr { border-color: #dfe7ee; }
.stButton > button, .stDownloadButton > button { border-radius: 9px; border: 1px solid #b8d2d5; background: #edf5f4; color: #285d61; font-weight: 650; }
.stButton > button:hover, .stDownloadButton > button:hover { border-color: #6b9e9c; background: #e1efed; color: #214e52; }
small, [data-testid="stCaptionContainer"] { color: var(--muted); }
</style>
""", unsafe_allow_html=True)

# A consistent, accessible chart palette and typography across all workspaces.
px.defaults.template = go.layout.Template(layout=go.Layout(
    font=dict(family="Inter, Segoe UI, sans-serif", color="#34465d", size=12),
    title=dict(font=dict(size=16, color="#294767"), x=0.02, xanchor="left"),
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#ffffff",
    colorway=["#527fa8", "#398f8a", "#6b987c", "#bd9150", "#8878a6", "#6d91a6", "#c47d6b"],
    xaxis=dict(showgrid=True, gridcolor="#edf1f5", zerolinecolor="#dfe6ed", linecolor="#dfe6ed"),
    yaxis=dict(showgrid=True, gridcolor="#edf1f5", zerolinecolor="#dfe6ed", linecolor="#dfe6ed"),
    legend=dict(bgcolor="rgba(255,255,255,.75)", bordercolor="#e7edf2", borderwidth=0)
))
px.defaults.color_discrete_sequence = ["#527fa8", "#398f8a", "#6b987c", "#bd9150", "#8878a6", "#6d91a6", "#c47d6b"]
px.defaults.color_continuous_scale = ["#eaf1f7", "#a9c4d4", "#6da9a6", "#398f8a", "#285b68"]

st.title("Enterprise AI Transformation Intelligence")
st.caption("Executive decision intelligence across workforce strategy, talent, operating performance, AI value realisation and responsible transformation.")
st.caption(f"MODEL REFRESH · {pd.Timestamp.now(tz='UTC').strftime('%d %b %Y · %H:%M UTC')} · REPORTING CURRENCY · USD")
st.info("DATA & MODEL DISCLOSURE · This environment uses a governed, internally consistent synthetic enterprise dataset for illustration. Figures are not connected to live company systems and must not be represented as actual operating or financial results.")

st.markdown("""
**An executive decision environment.** Each workspace connects operating signals to business implications, leadership choices and measurable actions. Financial values are presented in US dollars (USD); all underlying records are synthetic and illustrative.
""")

@st.cache_data
def build_enterprise_dataset(seed=42):
    r = random.Random(seed)
    units = ["Technology Services", "IT Consulting", "Staffing & Recruitment", "Managed Services", "Corporate Functions"]
    depts = {
        "Technology Services":["Application Engineering","Cloud & DevOps","Data & Analytics","Quality Engineering"],
        "IT Consulting":["Digital Transformation","Enterprise Architecture","Cybersecurity Advisory"],
        "Staffing & Recruitment":["US Staffing","India Recruitment","Recruitment Process Outsourcing"],
        "Managed Services":["Infrastructure Operations","Service Desk","Business Process Services"],
        "Corporate Functions":["Human Resources","Finance","Sales & Marketing","Legal & Compliance"]
    }
    cities = ["Bengaluru","Hyderabad","Pune","Chennai","Gurugram","Noida","Mumbai","Kochi"]
    levels = ["Associate","Senior Associate","Lead","Manager","Senior Manager","Director"]
    first = ["Aarav","Isha","Vihaan","Ananya","Arjun","Diya","Kabir","Meera","Rohan","Aadhya","Ibrahim","Nisha","Aditya","Sana","Kiran","Tara","Neil","Priya","Dev","Maya"]
    last = ["Sharma","Rao","Nair","Iyer","Reddy","Patel","Khan","Menon","Das","Kapoor","Thomas","Kulkarni","Bose","Fernandes","Joshi"]
    roles = {
        "Application Engineering":["Software Engineer","Senior Software Engineer","Engineering Lead","QA Engineer"],
        "Cloud & DevOps":["Cloud Engineer","DevOps Engineer","SRE"],
        "Data & Analytics":["Data Analyst","Data Engineer","Data Scientist"],
        "Quality Engineering":["QA Analyst","Automation Test Engineer"],
        "Digital Transformation":["Business Analyst","Transformation Consultant"],
        "Enterprise Architecture":["Solution Architect","Enterprise Architect"],
        "Cybersecurity Advisory":["Security Consultant","GRC Analyst"],
        "US Staffing":["US IT Recruiter","Account Manager","Sourcing Specialist"],
        "India Recruitment":["Technical Recruiter","Recruitment Lead","Talent Sourcer"],
        "Recruitment Process Outsourcing":["Recruitment Coordinator","RPO Recruiter"],
        "Infrastructure Operations":["Systems Engineer","Infrastructure Analyst"],
        "Service Desk":["Service Desk Analyst","IT Support Specialist"],
        "Business Process Services":["Process Associate","Operations Analyst"],
        "Human Resources":["HR Business Partner","HR Operations Specialist","Talent Acquisition Partner","L&D Specialist"],
        "Finance":["Financial Analyst","Payroll Specialist"],
        "Sales & Marketing":["Business Development Manager","Marketing Specialist"],
        "Legal & Compliance":["Compliance Analyst","Contracts Manager"]
    }
    rows=[]
    for i in range(1,1201):
        unit=r.choice(units); dept=r.choice(depts[unit]); role=r.choice(roles[dept]); level=r.choices(levels,[.30,.25,.20,.14,.08,.03])[0]
        exp=max(0, round(r.gauss({"Associate":1.5,"Senior Associate":3.5,"Lead":6,"Manager":9,"Senior Manager":12,"Director":16}[level],1.6),1))
        salary_base={"Associate":55000,"Senior Associate":85000,"Lead":130000,"Manager":190000,"Senior Manager":270000,"Director":380000}[level]
        salary=round(max(32000,r.gauss(salary_base, salary_base*.17)),0)
        ai_exposure=r.randint(25,95) if dept not in ["Legal & Compliance"] else r.randint(15,65)
        ai_skill=r.randint(1,5); training=r.choice(["Completed","Completed","In progress","Not started"])
        usage=r.choices(["Power user","Regular","Occasional","Not active"],[.14,.36,.30,.20])[0]
        rows.append({"employee_id":f"EMP{i:04d}","employee_name":f"{r.choice(first)} {r.choice(last)}","business_unit":unit,"department":dept,"job_title":role,"level":level,"location":r.choice(cities),"employment_type":r.choices(["Permanent","Contract"],[.78,.22])[0],"tenure_years":exp,"annual_salary_usd":salary,"ai_task_exposure_pct":ai_exposure,"ai_proficiency_1_5":ai_skill,"ai_training_status":training,"ai_usage_segment":usage,"manager_id":f"MGR{r.randint(1,95):03d}","performance_rating":r.choices([2,3,4,5],[.08,.34,.45,.13])[0],"critical_skill_gap":r.choice(["GenAI","Cloud","Data Engineering","Cybersecurity","AI Governance","None"])})
    employees=pd.DataFrame(rows)
    # Monthly adoption / economics series
    months=pd.date_range(end=pd.Timestamp.today().replace(day=1),periods=12,freq="MS")
    trend=[]
    for j,m in enumerate(months):
        active=min(.24+j*.043+r.uniform(-.018,.018),.72)
        trend.append({"month":m,"active_users_pct":round(active*100,1),"training_completion_pct":round(min(32+j*4.2+r.uniform(-2,2),82),1),"hours_released":int(950+j*410+r.randint(-100,100)),"modelled_savings_usd":round(max(0,j*45000+r.uniform(-20000,20000)),0),"ai_spend_usd":round(75000+j*11000,0)})
    trend=pd.DataFrame(trend)
    # Use-case portfolio
    workflows=["Resume parsing & matching","Candidate sourcing","Recruiter call summaries","Job description drafting","Interview scheduling","Code generation & review","Test case generation","Incident triage","Knowledge search","Employee query resolution","Payroll exception checks","Invoice processing","Proposal drafting","Sales research","Learning recommendations"]
    owners=["Talent Acquisition","Engineering","IT Operations","HR Operations","Finance","Sales"]
    cases=[]
    for i,w in enumerate(workflows,1):
        base=r.randint(500,7000); reduction=r.uniform(.12,.62); adoption=r.uniform(.28,.94); cost=r.randint(10000,180000)
        released=round(base*reduction*adoption,1); rate=r.uniform(35,95)
        cases.append({"use_case_id":f"AIU{i:02d}","use_case":w,"function":r.choice(owners),"status":r.choices(["In production","Pilot","Approved","Proposed"],[.48,.22,.18,.12])[0],"monthly_volume":base,"time_reduction_pct":round(reduction*100,1),"adoption_pct":round(adoption*100,1),"hours_released_month":released,"annualized_capacity_value_usd":round(released*12*rate,0),"annual_ai_cost_usd":cost,"risk_tier":r.choice(["Low","Medium","High"]),"human_oversight":r.choice(["Required","Required","Sample review","Not defined"]),"owner":r.choice(owners)})
    usecases=pd.DataFrame(cases)
    # TA requisitions and funnel
    reqs=[]
    for i in range(1,181):
        unit=r.choice(units[:4]); d=r.choice(sum([depts[u] for u in [unit]],[])); recruiter=r.choice(["Recruiter A","Recruiter B","Recruiter C","Recruiter D","Recruiter E","Recruiter F"])
        reqs.append({"requisition_id":f"REQ{i:04d}","business_unit":unit,"department":d,"job_title":r.choice(roles[d]),"recruiter":recruiter,"status":r.choices(["Open","Filled","On hold"],[.44,.48,.08])[0],"days_open":r.randint(4,95),"candidates_sourced":r.randint(12,110),"screened":r.randint(6,65),"interviewed":r.randint(2,25),"offers":r.randint(0,5),"hires":r.randint(0,2),"ai_assisted":r.random()<.63,"quality_score":round(r.uniform(2.8,4.8),1)})
    reqs=pd.DataFrame(reqs)
    # HR operations
    processes=["Employee queries","Onboarding","Payroll corrections","Leave & attendance","Benefits administration","Employee letters","Exit processing","Policy search"]
    ops=[]
    for p in processes:
        vol=r.randint(300,1800); auto=r.uniform(.18,.82)
        ops.append({"process":p,"monthly_cases":vol,"ai_automation_pct":round(auto*100,1),"sla_met_pct":round(r.uniform(86,99),1),"baseline_hours_per_case":round(r.uniform(.25,2.2),2),"current_hours_per_case":round(r.uniform(.12,1.6),2),"cost_per_case_usd":round(r.uniform(2,12),2),"owner":"HR Operations"})
    hr_ops=pd.DataFrame(ops)
    # Skills
    skill_names=["Generative AI","Prompt engineering","Python","Cloud architecture","Data engineering","Cybersecurity","Consultative selling","Stakeholder management","Talent intelligence","Change management","AI governance","Process mining"]
    skill_rows=[]
    for dept in employees.department.unique():
        subset=employees[employees.department==dept]
        for skill in skill_names:
            demand=r.randint(35,90); supply=r.randint(15,95)
            skill_rows.append({"department":dept,"skill":skill,"demand_index":demand,"supply_index":supply,"gap_index":max(0,demand-supply),"employees_assessed":len(subset)})
    skills=pd.DataFrame(skill_rows)


    # Synthetic project economics and delivery capacity.
    projects = []
    client_segments = ["Enterprise", "Mid-market", "SMB", "Public sector"]
    for i in range(1, 91):
        bu = r.choice(units[:4])
        revenue = r.randint(22, 265) * 1000
        delivery_cost = revenue * r.uniform(0.58, 0.84)
        billable = r.randint(4, 48)
        utilisation = r.uniform(0.58, 0.91)
        projects.append({
            "project_id": f"PRJ{i:03d}", "business_unit": bu,
            "client_segment": r.choice(client_segments),
            "service_line": r.choice(["Application development", "Cloud & infrastructure", "Consulting", "Staffing", "Managed services", "RPO"]),
            "monthly_revenue_usd": round(revenue),
            "monthly_delivery_cost_usd": round(delivery_cost),
            "billable_headcount": billable,
            "utilisation_pct": round(utilisation * 100, 1),
            "bench_fte": round(billable * (1 - utilisation), 1),
            "delivery_demand_fte": round(billable * r.uniform(0.94, 1.22), 1),
            "ai_enablement_pct": r.randint(15, 85),
            "project_health": r.choice(["Green", "Green", "Amber", "Red"]),
        })
    projects = pd.DataFrame(projects)

    # Role task architecture: modelled task mix for every role in the workforce.
    task_library = [
        ("Research and information synthesis", 0.78, 0.20),
        ("Routine documentation and reporting", 0.88, 0.10),
        ("Analysis and decision support", 0.48, 0.42),
        ("Stakeholder communication", 0.18, 0.42),
        ("Judgement, escalation and accountability", 0.08, 0.18),
    ]
    role_tasks = []
    for role in sorted(employees.job_title.unique()):
        role_people = employees[employees.job_title == role]
        role_exposure = float(role_people.ai_task_exposure_pct.mean()) / 100
        for task_name, base_auto, base_aug in task_library:
            auto = min(0.95, max(0.03, base_auto * (0.55 + role_exposure * 0.75)))
            augment = min(0.90 - auto, max(0.02, base_aug * (0.65 + role_exposure * 0.45)))
            human = max(0.01, 1 - auto - augment)
            total = auto + augment + human
            role_tasks.append({
                "job_title": role, "task": task_name,
                "task_time_share_pct": 20,
                "automation_potential_pct": round(auto / total * 100, 1),
                "augmentation_potential_pct": round(augment / total * 100, 1),
                "human_led_share_pct": round(human / total * 100, 1),
                "employees_in_role": len(role_people),
                "role_exposure_pct": round(role_exposure * 100, 1),
            })
    role_tasks = pd.DataFrame(role_tasks)

    # governance register
    risks=[]
    risk_names=["Unapproved public GenAI use","Customer data exposure","IP / code ownership","Bias in candidate screening","Hallucinated employee policy responses","Inadequate human review","Vendor model changes","Retention of sensitive prompts","Cross-border data handling","AI output quality drift"]
    for i,n in enumerate(risk_names,1):
        risks.append({"risk_id":f"R{i:03d}","risk":n,"category":r.choice(["Privacy","Security","Fairness","Legal","Operational","IP"]), "severity":r.choice(["High","Medium","Low"]),"status":r.choice(["Open","Mitigation in progress","Controlled","Accepted"]),"owner":r.choice(["CISO","CHRO","Legal","IT","Business owner"]),"review_date":date.today().isoformat(),"human_oversight":r.choice(["Defined","Partial","Missing"]),"approved_tools_only":r.choice(["Yes","No"])})
    risks=pd.DataFrame(risks)
    return employees,trend,usecases,reqs,hr_ops,skills,risks,role_tasks,projects

with st.sidebar:
    st.header("Industry context")
    industry = st.selectbox("Select industry", list(INDUSTRY_PROFILES.keys()), index=0,
        help="Switches the workforce, role taxonomy, AI use cases, processes, skills, risks, service lines and illustrative economics to an industry archetype.")
    st.caption("Industry archetype · synthetic planning model")
employees,trend,usecases,reqs,hr_ops,skills,risks,role_tasks,projects = apply_industry_profile(build_enterprise_dataset(), industry)
with st.sidebar:
    st.header("Organisation filters")
    unit_opts=["All"]+sorted(employees.business_unit.unique())
    unit=st.selectbox("Business unit",unit_opts)
    loc_opts=["All"]+sorted(employees.location.unique())
    loc=st.selectbox("Location",loc_opts)
    level_opts=["All"]+sorted(employees.level.unique())
    level=st.selectbox("Seniority",level_opts)
    st.divider()
    page=st.radio("CHRO workspaces",["Executive scorecard","Enterprise value realisation","Workforce intelligence","Talent acquisition","HR operations","HR function intelligence","Productivity & economics","Adoption & governance","Strategic scenario planning","Workforce transformation","Business & workforce planning","Data architecture","Admin: usage analytics"])
    st.caption(f"{industry} industry archetype · 1,200 synthetic workforce records · reproducible model version")

if not page.startswith("Admin:"):
    track_dashboard_usage(industry, page)

emp=employees.copy()
if unit!="All": emp=emp[emp.business_unit==unit]
if loc!="All": emp=emp[emp.location==loc]
if level!="All": emp=emp[emp.level==level]
unit_reqs=reqs if unit=="All" else reqs[reqs.business_unit==unit]

def metric_row(items):
    cols=st.columns(len(items))
    for c,(label,value,delta) in zip(cols,items):
        c.metric(label,value,delta)

METRIC_HELP = {
"Employees in scope":"Workforce records included after current organisation filters; this is a synthetic planning dataset.",
"Employees":"Number of workforce records in the selected population.",
"Active AI users":"Share labelled Power user or Regular. Usage segment is not proof of proficiency or business impact.",
"Power + regular users":"Share labelled Power user or Regular; occasional and inactive users are excluded.",
"AI training completed":"Share marked Completed. Course completion does not prove applied skill.",
"Training complete":"Share marked Completed. Completion does not prove competence or sustained adoption.",
"Average task exposure":"Estimated share of work tasks potentially affected by AI. Not job-loss probability or employee performance.",
"High task exposure":"Share with a modelled task-exposure score of 70% or more. Planning flag only.",
"Avg AI proficiency":"Illustrative average capability score on a 1–5 scale, not a formal assessment.",
"Critical skill gap flagged":"Share with a named skill gap other than None; a potential capability-development signal.",
"Hours released / month":"Estimated hours freed in a typical month. Not automatically cash savings or additional output.",
"Annualised capacity value":"Released hours converted using an assumed hourly labour value. Not booked savings or audited ROI.",
"AI portfolio spend":"Annual operating cost assigned to AI use cases in the illustrative portfolio (USD). ",
"Indicative net value ratio":"Rough comparison of modelled capacity value with AI spend; not Finance-approved ROI.",
"Annual AI run cost":"Annual operating cost of the use cases shown (USD). ",
"Modelled net capacity value":"Illustrative capacity value less modelled AI run cost; other costs may be excluded.",
"Average adoption":"Simple average adoption across use cases; each use case receives equal weight.",
"High-risk use cases":"Count labelled High risk in the AI portfolio; review controls before scaling.",
"Requisitions":"Number of modelled recruitment requisitions in scope.",
"Open requisitions":"Number currently labelled Open in the modelled dataset.",
"Avg days open":"Average age in days, not a true time-to-fill measure.",
"AI-assisted reqs":"Share flagged AI-assisted; does not prove better speed, quality or fairness.",
"Candidates sourced":"Total candidates sourced in the model; volume is not suitability.",
"Screen-to-interview":"Total interviews divided by total screened candidates; aggregate, not cohort-based conversion.",
"Offers":"Total offers recorded across selected requisitions.",
"Hires":"Total hires recorded; not necessarily accepted offers or employee starts.",
"Monthly HR cases":"Total HR service requests represented in a typical month.",
"Weighted automation":"Automation percentage weighted by process case volume.",
"SLA achieved":"Case-volume-weighted share meeting service target; not employee satisfaction or resolution quality.",
"Roles modelled":"Distinct job titles represented in selected workforce.",
"Employees represented":"Workforce represented by the role-level model; not a list of people to target.",
"High-change roles":"Roles with average exposure at or above 70%; redesign prompt, not redundancy list.",
"Avg automation potential":"Average modelled task share potentially automatable, not realised productivity.",
"Projects modelled":"Client projects represented in the selected business-unit view.",
"Monthly revenue":"Monthly project revenue run rate in USD; not reported company revenue.",
"Gross margin":"Revenue less modelled delivery cost divided by revenue; excludes unmodelled overheads.",
"Delivery utilisation":"Billable-headcount-weighted share of capacity used; higher is not always better.",
"Billable workforce":"Total billable headcount recorded across selected project records.",
"Modelled bench":"Estimated capacity not currently utilised; may not match demand by skill, place or timing.",
"Demand requirement":"Modelled FTE requirement attached to project records, not an approved hiring plan.",
"Monthly delivery cost":"Monthly delivery cost for projects in scope (USD). "
}
METRIC_HELP.update({
    "Use cases":"Number of AI workflows represented in the portfolio.",
    "In production":"Count of use cases labelled In production. Production status does not prove value or control effectiveness.",
    "Open risks":"Count of risks marked Open. Review owner, severity, due date and interim safeguards.",
    "High severity risks":"Count of risks rated High. Prioritise assessment and documented mitigation.",
    "High-exposure employees":"Employees in the selected scope whose modelled task exposure is 70% or higher; not an employment action list.",
    "Reskilling cohort":"Modelled number of employees assumed to participate in reskilling under the selected scenario.",
    "Training investment":"Illustrative programme cost based on cohort size multiplied by the assumed investment per employee.",
    "Capacity redeployed":"Share of estimated released hours assumed to be used for other productive work.",
    "FTE-equivalent capacity":"Monthly hours divided by 160. A capacity conversion, not a count of people or jobs.",
    "Employees in transition roles":"Workforce represented in roles above the selected task-exposure threshold.",
    "Potential redeployment cohort":"Scenario estimate based on reskilling participation multiplied by the assumed redeployment rate.",
    "Current AI proficiency":"Average illustrative 1–5 proficiency score for the selected transition cohort.",
    "In production":"Count of use cases labelled In production; status alone does not prove business impact.",
})
def explain(title, plain, interpretation, action, limit=None):
    st.markdown(f"#### {title}")
    st.markdown(f"**In plain English:** {plain}")
    st.markdown(f"**How to interpret it:** {interpretation}")
    st.markdown(f"**What leaders should do:** {action}")
    if limit: st.caption(f"Model limitation: {limit}")

def metric_row(items):
    cols=st.columns(len(items))
    for c,(label,value,delta) in zip(cols,items):
        c.metric(label,value,delta,help=METRIC_HELP.get(label,"Illustrative metric from illustrative dataset. See this page's interpretation notes."))

if page=="Executive scorecard":
    st.subheader("Executive performance & transformation overview")
    explain("Start here: what this workspace tells you","This is the leadership cockpit: workforce readiness, usage, potential work redesign and AI economics. Read the first metric row as people and readiness, and the second as modelled capacity and cost. Adoption is not productivity; capacity value is not cash saved. Agree the outcomes that matter, assign owners and have Finance validate benefits before using them in budgets or board packs.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    headcount=len(emp); active=emp.ai_usage_segment.isin(["Power user","Regular"]).mean()*100
    training=(emp.ai_training_status=="Completed").mean()*100
    exposure=emp.ai_task_exposure_pct.mean()
    monthly_hours=usecases.hours_released_month.sum()
    annual_value=usecases.annualized_capacity_value_usd.sum()
    spend=usecases.annual_ai_cost_usd.sum()
    roi=(annual_value-spend)/spend*100 if spend else 0
    metric_row([("Employees in scope",f"{headcount:,}",None),("Active AI users",f"{active:.1f}%","Power + regular"),("AI training completed",f"{training:.1f}%",None),("Average task exposure",f"{exposure:.1f}%","Not job-loss risk")])
    metric_row([("Hours released / month",f"{monthly_hours:,.0f}",None),("Annualised capacity value",f"${annual_value:,.0f}","Modelled capacity value"),("AI portfolio spend",f"${spend:,.0f}","Annual run cost"),("Indicative net value ratio",f"{roi:.0f}%","Not audited financial ROI")])

    # Business economics bridge: project portfolio and workforce cost are synthetic,
    # separately modelled populations; display them as planning indicators, not audited ratios.
    scoped_projects_score = projects if unit == "All" else projects[projects.business_unit == unit]
    project_revenue_monthly = float(scoped_projects_score.monthly_revenue_usd.sum())
    project_gross_profit_monthly = float((scoped_projects_score.monthly_revenue_usd - scoped_projects_score.monthly_delivery_cost_usd).sum())
    project_billable_fte = float(scoped_projects_score.billable_headcount.sum())
    payroll_run_rate = float(emp.annual_salary_usd.sum())
    metric_row([
        ("Annual salary run-rate", f"${payroll_run_rate:,.0f}", "Base salary only"),
        ("Project revenue / month", f"${project_revenue_monthly:,.0f}", "Synthetic portfolio"),
        ("Project gross margin", f"{project_gross_profit_monthly / max(1, project_revenue_monthly) * 100:.1f}%", "Before overheads"),
        ("Gross profit / project FTE", f"${project_gross_profit_monthly / max(1, project_billable_fte):,.0f}", "Monthly proxy"),
    ])
    st.caption("Business economics indicators are drawn from separate synthetic workforce and project populations. Do not divide or reconcile them as a company P&L without matched employee-to-project allocation, full loaded labour cost and Finance-approved source data.")
    c1,c2=st.columns(2)
    with c1: st.plotly_chart(px.line(trend,x="month",y=["active_users_pct","training_completion_pct"],markers=True,title="AI adoption and workforce enablement trend",labels={"value":"Percent","month":"Month","variable":"Measure"}),use_container_width=True)
    with c2: st.plotly_chart(px.bar(emp.groupby("business_unit",as_index=False).agg(headcount=("employee_id","count"),exposure=("ai_task_exposure_pct","mean")),x="business_unit",y="headcount",color="exposure",title="Workforce composition by business unit and task exposure"),use_container_width=True)
    explain("Reading the executive charts","The trend compares active usage with training completion. The workforce chart shows headcount by business unit; colour represents average task exposure.","If training rises faster than usage, learning may not be embedded in workflows. A large unit with high exposure deserves role-level investigation.","Ask leaders to explain the learning-to-usage gap and pilot high-volume workflows. Measure quality, cycle time and employee experience.")
    st.markdown("#### CHRO attention areas")
    flags=[("Workforce transition","Identify high-exposure roles where tasks are changing; validate with managers before workforce decisions."),("Capability build","Prioritise departments with a material demand-supply gap in GenAI, data, cloud and AI governance."),("Value realisation","Separate hours released from capacity redeployed and cash savings actually realised."),("Responsible deployment","Close high-severity risks and missing human-oversight controls before scaling.")]
    for h,b in flags: st.markdown(f"**{h}.** {b}")

    # A rules-based CHRO narrative, recalculated whenever the organisation filters change.
    high_exposure = int((emp.ai_task_exposure_pct >= 70).sum())
    high_exposure_pct = float((emp.ai_task_exposure_pct >= 70).mean() * 100) if len(emp) else 0.0
    training_usage_gap = training - active
    scoped_skills = skills[skills.department.isin(emp.department.unique())]
    skill_rank = scoped_skills.groupby("skill", as_index=False).agg(gap=("gap_index", "mean")).sort_values("gap", ascending=False)
    top_skill = skill_rank.iloc[0] if len(skill_rank) else pd.Series({"skill": "No skill data", "gap": 0})
    open_high_risks = int(((risks.severity == "High") & (risks.status == "Open")).sum())
    missing_oversight = int((risks.human_oversight == "Missing").sum())
    open_reqs = unit_reqs[unit_reqs.status == "Open"]
    avg_open_age = float(open_reqs.days_open.mean()) if len(open_reqs) else 0.0
    low_adoption_cases = int((usecases.adoption_pct < 50).sum())
    weighted_automation = float((hr_ops.monthly_cases * hr_ops.ai_automation_pct).sum() / max(1, hr_ops.monthly_cases.sum()))
    narrative = []
    if open_high_risks or missing_oversight:
        narrative.append((100 + open_high_risks*4 + missing_oversight*2, "Risk and control readiness", f"{open_high_risks} high-severity risks are marked Open and {missing_oversight} risk records show missing human oversight.", "Require accountable owners, interim safeguards, control-testing evidence and dated closure plans before scaling material AI use cases."))
    if training_usage_gap > 8:
        narrative.append((90 + min(20, training_usage_gap), "Learning is ahead of sustained usage", f"Training completion is {training:.1f}% versus active usage of {active:.1f}%, a {training_usage_gap:.1f}-point gap.", "Shift enablement from generic awareness to role-based workflow coaching, manager reinforcement and measured adoption."))
    if high_exposure_pct >= 35:
        narrative.append((85 + high_exposure_pct/5, "Role and task transition needs attention", f"{high_exposure:,} of {len(emp):,} people in scope ({high_exposure_pct:.1f}%) are in roles with task exposure of 70% or higher.", "Run task-level reviews for exposed role families, validate work with employees and managers, and define reskilling and redeployment pathways before redesign decisions."))
    if float(top_skill.gap) >= 25:
        narrative.append((80 + float(top_skill.gap)/5, "Capability supply may constrain transformation", f"{top_skill['skill']} has the largest modelled demand-supply gap (index {float(top_skill.gap):.1f}).", f"Validate {top_skill['skill']} requirements against the business roadmap, then decide what to build internally, recruit or access through partners."))
    if len(open_reqs) and avg_open_age >= 35:
        narrative.append((75 + avg_open_age/10, "Recruitment demand needs intervention", f"{len(open_reqs):,} open modelled requisitions average {avg_open_age:.1f} days open in this business-unit scope.", "Segment aged roles by criticality and skill scarcity; agree hiring-manager response commitments and review sourcing conversion before adding recruiter capacity."))
    if low_adoption_cases >= 4:
        narrative.append((70 + low_adoption_cases, "AI portfolio adoption is uneven", f"{low_adoption_cases} of {len(usecases)} portfolio use cases have adoption below 50%.", "Identify workflow friction—fit, access, trust, training or quality—and fix or stop low-adoption use cases rather than counting licences."))
    if weighted_automation < 55:
        narrative.append((65 + 55-weighted_automation, "HR service redesign opportunity", f"Volume-weighted automation coverage across HR operations is {weighted_automation:.1f}%.", "Select high-volume employee journeys for simplification and controlled automation; protect exceptions and monitor resolution quality."))
    narrative.append((60, "Convert modelled productivity into business outcomes", f"The portfolio estimates {monthly_hours:,.0f} hours released monthly and ${annual_value:,.0f} in annualised capacity value against ${spend:,.0f} in annual AI run cost.", "Assign business owners to material use cases and document where capacity goes: growth, service, backlog, quality or avoided hiring. Finance must validate any cash benefit."))
    narrative.sort(key=lambda x: x[0], reverse=True)
    top_five = narrative[:5]
    scope = "All business units" if unit == "All" else unit
    if loc != "All": scope += f" · {loc}"
    if level != "All": scope += f" · {level}"
    st.divider()
    st.markdown("### CHRO executive narrative")
    st.caption(f"Leadership briefing · Current organisational scope: {scope} · Analytical model output")
    st.markdown("#### Executive assessment")
    st.write(f"The selected view contains **{headcount:,} workforce records**. Active AI usage is **{active:.1f}%**, training completion is **{training:.1f}%**, and average task exposure is **{exposure:.1f}%**. The AI portfolio estimates **{monthly_hours:,.0f} hours of capacity released per month**. The leadership challenge is to convert adoption and modelled capacity into measurable business outcomes while building workforce capability and maintaining responsible human oversight.")
    st.markdown("#### Five priorities requiring leadership attention")
    for number, (_, title, signal, action) in enumerate(top_five, 1):
        with st.expander(f"{number}. {title}", expanded=(number == 1)):
            st.markdown(f"**What the data says:** {signal}")
            st.markdown(f"**CHRO recommendation:** {action}")
    st.markdown("#### 30–60–90 day CHRO agenda")
    agenda = st.columns(3)
    for col, heading, body in zip(agenda,
        ["Days 0–30 · Establish the facts", "Days 31–60 · Run interventions", "Days 61–90 · Prove outcomes"],
        ["Validate baselines and owners; confirm risk controls and human review; select priority roles and workflows.",
         "Launch role-based coaching, task redesign and capability pathways; address aged critical requisitions and HR service friction.",
         "Review quality, cycle time, adoption and redeployment; have Finance validate realised or avoided cost; scale only with evidence."]):
        with col:
            st.markdown(f"**{heading}**")
            st.write(body)
    st.markdown("#### Decisions to request from the leadership team")
    st.markdown("1. Confirm the priority workflows and role families.\n2. Nominate business owners and a Finance partner for value validation.\n3. Approve risk and human-oversight reviews before scaling.\n4. Track capacity released separately from redeployment and cash savings.")
    st.markdown("#### CHRO meeting talk track")
    st.info("Our objective is not to automate for its own sake or turn task exposure into a headcount conversation. It is to redesign work responsibly, improve service and delivery, build skills ahead of demand, and prove where productivity is actually being realised. We will scale only where business value, workforce readiness and governance evidence move together.")
    report = ["# CHRO Executive Narrative", f"**Scope:** {scope}", "**Data status:** Illustrative enterprise dataset, not actual company performance.", "", "## Executive assessment", f"{headcount:,} workforce records; active AI usage {active:.1f}%; training completion {training:.1f}%; average task exposure {exposure:.1f}%; modelled monthly capacity released {monthly_hours:,.0f} hours.", "", "## Five leadership priorities"]
    for number, (_, title, signal, action) in enumerate(top_five, 1):
        report += [f"### {number}. {title}", signal, f"**Recommended action:** {action}", ""]
    report += ["## 30-60-90 day agenda", "- **0–30 days:** Validate baselines, owners, risk controls and priority workflows/roles.", "- **31–60 days:** Run adoption coaching, task redesign and capability interventions; address critical hiring and HR service friction.", "- **61–90 days:** Validate quality, cycle time, adoption and redeployment; Finance reviews any realised or avoided cost.", "", "## Leadership decisions", "1. Confirm priority workflows and role families.\n2. Nominate business owners and a Finance partner.\n3. Approve risk and human-oversight reviews.\n4. Track released capacity separately from redeployment and cash savings.", "", "## CHRO talk track", "Redesign work responsibly, improve service and delivery, build skills ahead of demand, and prove where productivity is realised. Scale only where business value, workforce readiness and governance evidence move together.", "", "**All data are synthetic and for planning purposes only.**"]
    st.download_button("Download CHRO executive narrative", "\n".join(report), "chro_executive_narrative.md", "text/markdown")
    st.caption("Scope note: workforce metrics follow business unit, location and seniority filters. Skill priorities reflect departments represented in that workforce scope (department-level index, not location- or seniority-specific). Recruitment and project economics follow business unit only. AI portfolio, risk register and HR operations figures are enterprise-wide.")
    st.caption("This narrative is rules-based and derived from illustrative dataset and current filters. It is not an AI-generated opinion, actual company report or forecast.")

elif page=="Enterprise value realisation":
    st.subheader("Enterprise value realisation")
    explain(
        "Start here: turn people strategy into economic evidence",
        "This workspace connects talent, learning, HR operations, workforce deployment and AI-enabled productivity to distinct business-value categories. It is an illustrative value model, not a record of actual savings.",
        "Capacity value, cost avoidance, revenue protection and incremental gross profit are different benefit types. They must not be added together or booked as savings without a baseline, attribution and Finance approval.",
        "Select a small number of initiatives, assign a business owner and Finance partner, then replace every illustrative assumption with validated operating and financial evidence.",
        "The current dataset is synthetic. All initiative outputs below are planning estimates and have no Finance-validated or realised status."
    )

    scoped_projects_value = projects if unit == "All" else projects[projects.business_unit == unit]
    annual_salary_scope = float(emp.annual_salary_usd.sum())
    monthly_revenue_scope = float(scoped_projects_value.monthly_revenue_usd.sum())
    monthly_delivery_cost_scope = float(scoped_projects_value.monthly_delivery_cost_usd.sum())
    monthly_gross_profit_scope = monthly_revenue_scope - monthly_delivery_cost_scope
    billable_fte_scope = float(scoped_projects_value.billable_headcount.sum())
    bench_fte_scope = float(scoped_projects_value.bench_fte.sum())
    project_margin_scope = monthly_gross_profit_scope / max(1.0, monthly_revenue_scope)
    gross_profit_per_fte = monthly_gross_profit_scope / max(1.0, billable_fte_scope)
    open_reqs_value = unit_reqs[unit_reqs.status == "Open"]
    avg_open_days_value = float(open_reqs_value.days_open.mean()) if len(open_reqs_value) else 0.0
    hr_monthly_cases = float(hr_ops.monthly_cases.sum())
    hr_hours_saved_month = float((hr_ops.monthly_cases * (hr_ops.baseline_hours_per_case - hr_ops.current_hours_per_case).clip(lower=0) * hr_ops.ai_automation_pct / 100).sum())
    ai_capacity_annual = float(usecases.annualized_capacity_value_usd.sum())
    ai_run_cost_annual = float(usecases.annual_ai_cost_usd.sum())

    st.markdown("#### Enterprise people economics")
    metric_row([
        ("Annual salary run-rate", f"${annual_salary_scope:,.0f}", "Base salary; excludes on-costs"),
        ("Monthly project revenue", f"${monthly_revenue_scope:,.0f}", "Synthetic project portfolio"),
        ("Monthly project gross profit", f"${monthly_gross_profit_scope:,.0f}", "Before overheads"),
        ("Project gross margin", f"{project_margin_scope*100:.1f}%", "Synthetic portfolio"),
    ])
    metric_row([
        ("Project billable FTE", f"{billable_fte_scope:,.0f}", "Project records"),
        ("Modelled bench", f"{bench_fte_scope:,.1f} FTE", "Not necessarily deployable"),
        ("Gross profit / billable FTE", f"${gross_profit_per_fte:,.0f}", "Monthly proxy"),
        ("Open requisitions", f"{len(open_reqs_value):,}", f"Average age {avg_open_days_value:.0f} days"),
    ])
    st.caption("Salary run-rate and project economics are separate synthetic populations. The dashboard does not currently map employee-level compensation to project assignments; therefore it does not claim a labour-cost ratio, audited revenue per employee or company-wide workforce ROI.")

    st.markdown("#### Value model assumptions")
    st.write("Use these controls to stress-test potential value. They are scenario assumptions, not measured outcomes.")
    a1, a2, a3 = st.columns(3)
    with a1:
        hiring_days_recovered = st.slider("Open requisition days recovered", 0, 45, 10, 5, key="ev_hiring_days")
        vacancy_value_per_day = st.number_input("Illustrative gross contribution per vacancy-day (USD)", min_value=0, max_value=10000, value=300, step=50, key="ev_vacancy_value")
    with a2:
        learning_cohort_pct = st.slider("Workforce participating in targeted reskilling", 0, 40, 10, 5, key="ev_learning_cohort")
        learning_deployment_pct = st.slider("Reskilled cohort deployed to productive work", 0, 100, 60, 5, key="ev_learning_deploy")
    with a3:
        bench_uplift_pct = st.slider("Share of modelled bench deployed", 0, 100, 25, 5, key="ev_bench_deploy")
        value_realisation_pct = st.slider("Value realisation assumption", 0, 100, 50, 5, key="ev_realisation")
    b1, b2 = st.columns(2)
    with b1:
        implementation_investment = st.number_input("One-time transformation investment (USD)", min_value=0, max_value=10000000, value=150000, step=10000, key="ev_implementation")
    with b2:
        annual_programme_run_cost = st.number_input("Annual programme / technology run cost (USD)", min_value=0, max_value=10000000, value=90000, step=5000, key="ev_run_cost")

    # Initiative values are deliberately kept in separate benefit categories.
    # The realisation control is a scenario haircut, not evidence of realised benefit.
    hr_capacity_value = hr_hours_saved_month * 12 * 45 * (value_realisation_pct / 100)
    ai_capacity_value = ai_capacity_annual * (value_realisation_pct / 100)
    learning_people = len(emp) * learning_cohort_pct / 100
    learning_deployed_people = learning_people * learning_deployment_pct / 100
    learning_capacity_value = learning_deployed_people * 12000 * (value_realisation_pct / 100)
    bench_gross_profit = bench_fte_scope * gross_profit_per_fte * 12 * (bench_uplift_pct / 100) * (value_realisation_pct / 100)
    vacancy_revenue_protected = len(open_reqs_value) * hiring_days_recovered * vacancy_value_per_day * (value_realisation_pct / 100)
    retention_cost_avoidance = len(emp) * 0.02 * (annual_salary_scope / max(1, len(emp))) * 0.35 * (value_realisation_pct / 100)

    initiatives = pd.DataFrame([
        {"Initiative":"Open requisition acceleration","Accountable function":"Talent Acquisition + business leaders","Benefit category":"Revenue protection","Illustrative gross benefit (USD)":round(vacancy_revenue_protected),"Evidence status":"Synthetic scenario estimate"},
        {"Initiative":"Targeted reskilling and internal deployment","Accountable function":"L&D + Workforce Planning","Benefit category":"Redeployed capacity value","Illustrative gross benefit (USD)":round(learning_capacity_value),"Evidence status":"Synthetic scenario estimate"},
        {"Initiative":"HR service redesign and automation","Accountable function":"HR Operations","Benefit category":"Capacity value","Illustrative gross benefit (USD)":round(hr_capacity_value),"Evidence status":"Synthetic scenario estimate"},
        {"Initiative":"AI-enabled workflow productivity","Accountable function":"Business owners + Technology","Benefit category":"Capacity value","Illustrative gross benefit (USD)":round(ai_capacity_value),"Evidence status":"Synthetic scenario estimate"},
        {"Initiative":"Bench-to-billable deployment","Accountable function":"Delivery + Workforce Planning","Benefit category":"Incremental gross profit potential","Illustrative gross benefit (USD)":round(bench_gross_profit),"Evidence status":"Synthetic scenario estimate"},
        {"Initiative":"Critical talent retention","Accountable function":"HRBP + business leaders","Benefit category":"Cost avoidance potential","Illustrative gross benefit (USD)":round(retention_cost_avoidance),"Evidence status":"Synthetic scenario estimate"},
    ])
    total_modelled_benefit = float(initiatives["Illustrative gross benefit (USD)"].sum())
    total_cost = float(implementation_investment + annual_programme_run_cost)
    modelled_net_opportunity = total_modelled_benefit - total_cost
    st.caption("Additional fixed scenario assumptions: HR capacity valued at USD 45 per hour; reskilled deployment contribution at USD 12,000 per person-year; retention assumes avoided exits equal to 2% of the selected population and replacement cost equal to 35% of average base salary. Validate or replace these assumptions before any business case.")
    st.markdown("#### Value opportunity portfolio")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Illustrative gross opportunity", f"${total_modelled_benefit:,.0f}")
    m2.metric("Investment + annual run cost", f"${total_cost:,.0f}")
    m3.metric("Indicative net opportunity", f"${modelled_net_opportunity:,.0f}")
    m4.metric("Value realisation assumption", f"{value_realisation_pct}%")
    st.caption("Net opportunity is a scenario arithmetic result, not net savings or ROI. Benefit categories may overlap—for example, redeployment and bench deployment—and must not be summed into a business case until double counting is removed.")
    st.dataframe(initiatives, use_container_width=True, hide_index=True, column_config={"Illustrative gross benefit (USD)":st.column_config.NumberColumn("Illustrative gross benefit (USD)", format="$%0.0f")})
    st.download_button("Download initiative value model", initiatives.to_csv(index=False).encode("utf-8"), "initiative_value_model_synthetic.csv", "text/csv")

    st.markdown("#### Value composition and evidence discipline")
    value_chart = px.bar(initiatives, x="Initiative", y="Illustrative gross benefit (USD)", color="Benefit category", title="Illustrative value opportunity by people initiative", hover_data=["Accountable function", "Evidence status"])
    value_chart.update_layout(xaxis_tickangle=-25, yaxis_tickprefix="$", yaxis_tickformat="~s")
    st.plotly_chart(value_chart, use_container_width=True)
    evidence = pd.DataFrame([
        {"Evidence stage":"Estimated","Definition":"Model or scenario assumption","Required proof":"Documented assumptions and calculation owner","Permitted financial claim":"Potential / illustrative value"},
        {"Evidence stage":"Measured","Definition":"Observed against a comparable baseline","Required proof":"Source-system records, period, denominator and quality guardrails","Permitted financial claim":"Measured operational benefit"},
        {"Evidence stage":"Finance-validated","Definition":"Attributable benefit approved by Finance","Required proof":"Baseline, counterfactual, full cost, attribution and approval evidence","Permitted financial claim":"Approved benefit / savings category"},
        {"Evidence stage":"Realised","Definition":"Benefit reflected in actual financial or operating result","Required proof":"GL, payroll, invoice, budget or revenue evidence and owner sign-off","Permitted financial claim":"Realised cash / cost / revenue outcome"},
    ])
    st.dataframe(evidence, use_container_width=True, hide_index=True)
    st.markdown("#### Function-to-business outcome map")
    outcome_map = pd.DataFrame([
        {"HR / people function":"Talent Acquisition","Operational outcome":"Critical roles filled; faster deployment","Potential business outcome":"Revenue protected; vacancy and agency cost reduced","Core proof":"ATS stage dates + project start dates + Finance-approved vacancy model"},
        {"HR / people function":"Learning & Development","Operational outcome":"Demonstrated proficiency; time to competence","Potential business outcome":"Internal skill fill; lower external hiring; improved delivery margin","Core proof":"LMS assessment + skills profile + project assignment + delivery results"},
        {"HR / people function":"HR Operations","Operational outcome":"Lower cycle time; fewer repeat contacts","Potential business outcome":"Lower cost-to-serve; more HR capacity for strategic work","Core proof":"Case telemetry + loaded cost rates + quality and satisfaction"},
        {"HR / people function":"HR Business Partners","Operational outcome":"Retention, workforce mix and manager effectiveness","Potential business outcome":"Lower replacement cost; workforce productivity and continuity","Core proof":"HRIS events + payroll + business outcome cohorts"},
        {"HR / people function":"Total Rewards","Operational outcome":"Pay equity, compensation mix and benefit utilisation","Potential business outcome":"Compensation cost efficiency; retention and talent attraction","Core proof":"Payroll + market data + retention + approved reward scenarios"},
        {"HR / people function":"Workforce Planning","Operational outcome":"Demand-supply match; internal mobility; bench deployment","Potential business outcome":"Lower contractor spend; reduced bench; faster revenue delivery","Core proof":"Skills inventory + project demand + assignment + finance actuals"},
    ])
    st.dataframe(outcome_map, use_container_width=True, hide_index=True)
    st.markdown("#### Finance-grade benefit record: minimum evidence")
    st.markdown("- **Baseline:** agreed starting value, population, period and source system.\n- **Intervention:** what changed, when, where and for whom.\n- **Outcome:** measured post-intervention result using a comparable denominator and quality measure.\n- **Attribution:** how the initiative's contribution is separated from demand, pricing, mix, market or other changes.\n- **Full cost:** implementation, people time, licences, integration, support and ongoing operating cost.\n- **Approval:** named business owner, metric owner and Finance approver with evidence reference and review date.")
    st.warning("No initiative in this synthetic model is measured, Finance-validated or realised. Replace scenario inputs with company data and attach evidence before presenting any benefit as actual business impact.")

elif page=="Workforce intelligence":
    st.subheader("Workforce, roles, skills and transition")
    explain("Start here: what this workspace tells you","This workspace describes workforce composition, AI-affected task content, capability and possible skill shortages. Task exposure describes work, not people; it is not a redundancy signal. Use it to prioritise role interviews, skills assessments and learning investments. Validate with employees and role owners; never use modelled workforce indicators for individual employment decisions.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    metric_row([("Employees",f"{len(emp):,}",None),("High task exposure",f"{(emp.ai_task_exposure_pct>=70).mean()*100:.1f}%","70%+ task exposure"),("Avg AI proficiency",f"{emp.ai_proficiency_1_5.mean():.2f}/5",None),("Critical skill gap flagged",f"{(emp.critical_skill_gap!='None').mean()*100:.1f}%",None)])
    c1,c2=st.columns(2)
    with c1: st.plotly_chart(px.box(emp,x="business_unit",y="ai_task_exposure_pct",color="business_unit",title="AI task exposure distribution across business units"),use_container_width=True)
    with c2:
        d=emp.groupby("department",as_index=False).agg(proficiency=("ai_proficiency_1_5","mean"),exposure=("ai_task_exposure_pct","mean")).sort_values("exposure",ascending=False).head(12)
        st.plotly_chart(px.bar(d,x="exposure",y="department",orientation="h",color="proficiency",title="Department-level task exposure and AI proficiency"),use_container_width=True)
    skill_view=skills.groupby("skill",as_index=False)[["demand_index","supply_index","gap_index"]].mean().sort_values("gap_index",ascending=False)
    st.plotly_chart(px.bar(skill_view.head(10),x="gap_index",y="skill",orientation="h",title="Priority capability gaps: demand compared with available skills"),use_container_width=True)
    st.caption("Exposure is a task-level estimate for planning purposes. It does not predict job loss, redundancy or employee performance.")
    explain("Reading workforce charts","The box plot shows the spread of exposure within units; the department chart compares exposure and proficiency; the skills chart ranks illustrative demand-supply gaps.","Wide distributions mean people in the same unit may do different work. High exposure with low proficiency may indicate a support need, not a person to replace.","Validate gaps with role owners, assess adjacent skills and measure applied capability—not course attendance alone.")
    st.dataframe(emp[["employee_id","business_unit","department","job_title","level","location","ai_task_exposure_pct","ai_proficiency_1_5","ai_training_status","critical_skill_gap"]].head(100),use_container_width=True,hide_index=True)

elif page=="Talent acquisition":
    st.subheader("Talent acquisition & staffing performance")
    explain("Start here: what this workspace tells you","This workspace follows recruiting demand, requisition ageing, funnel activity and hires. Sourcing is the top of the funnel; interviews, offers and hires are downstream outcomes. Ageing may reflect scarce skills, slow decisions or unrealistic requirements—not just recruiter performance. Prioritise critical roles and diagnose conversion by role difficulty, manager responsiveness and candidate experience.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    filled=unit_reqs[unit_reqs.status=="Filled"]
    metric_row([("Requisitions",f"{len(unit_reqs):,}",None),("Open requisitions",f"{(unit_reqs.status=='Open').sum():,}",None),("Avg days open",f"{unit_reqs.days_open.mean():.1f}",None),("AI-assisted reqs",f"{unit_reqs.ai_assisted.mean()*100:.1f}%",None)])
    metric_row([("Candidates sourced",f"{unit_reqs.candidates_sourced.sum():,}",None),("Screen-to-interview",f"{unit_reqs.interviewed.sum()/max(1,unit_reqs.screened.sum())*100:.1f}%",None),("Offers",f"{unit_reqs.offers.sum():,}",None),("Hires",f"{unit_reqs.hires.sum():,}",None)])
    c1,c2=st.columns(2)
    with c1: st.plotly_chart(px.histogram(unit_reqs,x="days_open",color="status",title="Open requisition ageing profile"),use_container_width=True)
    with c2: st.plotly_chart(px.bar(unit_reqs.groupby("recruiter",as_index=False).agg(reqs=("requisition_id","count"),hires=("hires","sum")),x="recruiter",y="hires",color="reqs",title="Recruiter workload and hiring outcomes"),use_container_width=True)
    st.dataframe(unit_reqs[["requisition_id","business_unit","job_title","recruiter","status","days_open","candidates_sourced","screened","interviewed","offers","hires","ai_assisted","quality_score"]],use_container_width=True,hide_index=True)
    explain("Reading requisition ageing and recruiter output","Ageing prioritises roles by time open. Recruiter output compares hires with requisition workload.","Ageing is a signal, not a diagnosis. Recruiters handling harder roles or larger workloads should not be compared on raw hires alone.","Segment by role difficulty, priority, recruiter capacity and manager responsiveness. Pair speed with quality and candidate experience.")
elif page=="HR operations":
    st.subheader("HR service delivery and process automation")
    explain("Start here: what this workspace tells you","This workspace examines service demand, automation coverage, service-level performance and estimated staff time released. High-volume processes may offer more improvement opportunity even with lower automation. SLA achievement does not prove the employee issue was solved. Simplify processes first, retain escalation routes and measure resolution quality and satisfaction.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    ops=hr_ops.copy()
    ops["hours_released_month"]=ops.monthly_cases*(ops.baseline_hours_per_case-ops.current_hours_per_case)*ops.ai_automation_pct/100
    ops["monthly_cost_usd"]=ops.monthly_cases*ops.cost_per_case_usd
    metric_row([("Monthly HR cases",f"{ops.monthly_cases.sum():,}",None),("Weighted automation",f"{(ops.monthly_cases*ops.ai_automation_pct).sum()/ops.monthly_cases.sum():.1f}%",None),("SLA achieved",f"{(ops.monthly_cases*ops.sla_met_pct).sum()/ops.monthly_cases.sum():.1f}%",None),("Hours released / month",f"{ops.hours_released_month.sum():,.0f}",None)])
    c1,c2=st.columns(2)
    with c1: st.plotly_chart(px.bar(ops,x="process",y="ai_automation_pct",color="sla_met_pct",title="HR process automation coverage and service performance"),use_container_width=True)
    with c2: st.plotly_chart(px.scatter(ops,x="monthly_cases",y="hours_released_month",size="monthly_cost_usd",color="process",title="HR service demand compared with capacity released"),use_container_width=True)
    st.dataframe(ops,use_container_width=True,hide_index=True,column_config={"cost_per_case_usd":st.column_config.NumberColumn("Cost per case (USD)",format="$%.2f"),"monthly_cost_usd":st.column_config.NumberColumn("Monthly process cost (USD)",format="$%.0f")})
    explain("Reading HR process charts","The bar chart compares automation coverage and SLA performance. The scatter compares case volume with estimated hours released; bubble size represents process cost.","High-volume processes with low automation and weak SLA may be redesign candidates. A large cost bubble is not proof of savings.","Map the employee journey, remove avoidable contacts, pilot with human escalation and measure quality before scaling.")
elif page=="Productivity & economics":
    st.subheader("AI portfolio, productivity and economics")
    explain("Start here: what this workspace tells you","Separate activity, capacity and financial value. Adoption is usage; hours released estimate time freed; capacity value converts hours into assumed labour value. None alone proves cash savings. For each use case, baseline the process, measure quality and cycle time, validate time saved and document where capacity went. Finance must validate any cash benefit.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    u=usecases.copy()
    total_hours=u.hours_released_month.sum(); value=u.annualized_capacity_value_usd.sum(); cost=u.annual_ai_cost_usd.sum()
    metric_row([("Use cases",f"{len(u)}",None),("In production",f"{(u.status=='In production').sum()}",None),("Hours released / month",f"{total_hours:,.0f}",None),("Annualised capacity value",f"${value:,.0f}",None)])
    metric_row([("Annual AI run cost",f"${cost:,.0f}",None),("Modelled net capacity value",f"${value-cost:,.0f}",None),("Average adoption",f"{u.adoption_pct.mean():.1f}%",None),("High-risk use cases",f"{(u.risk_tier=='High').sum()}",None)])
    c1,c2=st.columns(2)
    with c1: st.plotly_chart(px.bar(u.sort_values("hours_released_month",ascending=False),x="hours_released_month",y="use_case",orientation="h",color="status",title="Estimated monthly capacity released by AI use case"),use_container_width=True)
    with c2:
        portfolio_scatter = px.scatter(u,x="adoption_pct",y="hours_released_month",size="annual_ai_cost_usd",color="risk_tier",hover_name="use_case",hover_data={"annual_ai_cost_usd":":$,.0f"},title="AI use-case adoption compared with estimated capacity released",labels={"annual_ai_cost_usd":"Annual AI run cost (USD)"})
        st.plotly_chart(portfolio_scatter,use_container_width=True)
    st.dataframe(u,use_container_width=True,hide_index=True,column_config={"annualized_capacity_value_usd":st.column_config.NumberColumn("Annualised capacity value (USD)",format="$%.0f"),"annual_ai_cost_usd":st.column_config.NumberColumn("Annual AI run cost (USD)",format="$%.0f")})
    explain("Reading the AI portfolio charts","The bar chart ranks use cases by estimated hours released. The scatter compares adoption with released hours; bubble size shows annual cost and colour shows risk.","High adoption with low hours may still improve quality or risk. High hours with low adoption suggests unrealised potential. High-cost, high-risk cases need stronger evidence and controls.","Compare business value, output quality, risk, user experience and cost-to-serve—not hours alone.")
    st.warning("Capacity value is an illustrative model, not booked savings. Finance validation is required before claiming cost reduction or ROI.")

elif page=="Adoption & governance":
    st.subheader("AI adoption, employee enablement and responsible use")
    explain("Start here: what this workspace tells you","Adoption is behaviour; governance is permission to scale responsibly. Frequent use does not prove safe or effective use, and a risk marked Controlled still needs evidence. Define approved tools, data boundaries, human review, escalation and periodic testing. This illustrative control register is not an audit or evidence of actual control effectiveness.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    metric_row([("Power + regular users",f"{emp.ai_usage_segment.isin(['Power user','Regular']).mean()*100:.1f}%",None),("Training complete",f"{(emp.ai_training_status=='Completed').mean()*100:.1f}%",None),("Open risks",f"{(risks.status=='Open').sum()}",None),("High severity risks",f"{(risks.severity=='High').sum()}",None)])
    c1,c2=st.columns(2)
    with c1: st.plotly_chart(px.histogram(emp,x="ai_usage_segment",color="business_unit",title="Workforce distribution by AI usage frequency"),use_container_width=True)
    with c2: st.plotly_chart(px.histogram(risks,x="severity",color="status",title="AI risk exposure by severity and control status"),use_container_width=True)
    st.markdown("#### AI governance register")
    st.dataframe(risks,use_container_width=True,hide_index=True)
    st.markdown("#### Adoption and capability gaps")
    gap=emp.groupby(["business_unit","ai_training_status"],as_index=False).size()
    st.plotly_chart(px.bar(gap,x="business_unit",y="size",color="ai_training_status",title="AI enablement completion by business unit"),use_container_width=True)
    st.caption("Governance fields illustrate the type of control evidence a CHRO should review.")
    explain("Reading adoption and risk distribution","The usage chart groups people by usage segment; the risk chart groups items by severity and status; the training chart compares completion by business unit.","A large occasional-user group may mean access without embedded habits. High-severity open risks need owners, due dates and interim controls.","Review adoption alongside business outcomes and risk alongside control evidence. Ask for control testing, not just a green status label.")

elif page=="Strategic scenario planning":
    st.subheader("Strategic scenario planning")
    explain("Start here: what this workspace tells you","Use this workspace to test assumptions before presenting an investment or workforce proposal. It answers “what if these assumptions hold?”, not “what will happen?”. Run conservative, central and ambitious cases; document evidence, dependencies, accountable owners and confidence before committing resources.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    st.write("Stress-test adoption, productivity realisation, redeployment and capability investment assumptions. Outputs are planning scenarios—not forecasts or approved financial commitments.")
    c1,c2=st.columns(2)
    with c1:
        adoption_target=st.slider("Target active AI adoption",20,100,65,5,format="%d%%")
        productivity_realisation=st.slider("Share of modelled time saving realised",10,90,50,5,format="%d%%")
        redeployment_rate=st.slider("Released capacity redeployed",0,100,70,5,format="%d%%")
    with c2:
        reskill_participation=st.slider("High-exposure employees included in reskilling",10,100,70,5,format="%d%%")
        training_cost=st.number_input("Reskilling investment per employee (USD)",min_value=250,max_value=25000,value=2500,step=250)
        planning_horizon=st.selectbox("Planning horizon",["12 months","24 months","36 months"])
    high_exposure=emp[emp.ai_task_exposure_pct>=70]
    target_reskill=int(len(high_exposure)*reskill_participation/100)
    observed_adoption=max(1,float(usecases.adoption_pct.mean()))
    full_adoption_hours=float(usecases.hours_released_month.sum())/(observed_adoption/100)
    scenario_hours=full_adoption_hours*(adoption_target/100)*(productivity_realisation/100)
    redeployed_hours=scenario_hours*(redeployment_rate/100)
    fte_capacity=redeployed_hours/160
    avg_hourly_cost=float(emp.annual_salary_usd.mean())/2080 if len(emp) else 0
    capacity_value_usd=redeployed_hours*12*avg_hourly_cost
    horizon_months=int(planning_horizon.split()[0])
    investment_usd=target_reskill*training_cost
    st.markdown("#### Modelled workforce and investment")
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Employees in scope",f"{len(emp):,}")
    c2.metric("High-exposure employees",f"{len(high_exposure):,}")
    c3.metric("Reskilling cohort",f"{target_reskill:,}")
    c4.metric("Training investment",f"${investment_usd:,.0f}")
    st.markdown("#### Modelled operating outcomes")
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Hours released / month",f"{scenario_hours:,.0f}")
    c2.metric("Capacity redeployed",f"{redeployed_hours:,.0f} hrs/mo")
    c3.metric("FTE-equivalent capacity",f"{fte_capacity:,.1f}")
    c4.metric("Annualised capacity value",f"${capacity_value_usd:,.0f}")
    fig=go.Figure()
    fig.add_trace(go.Bar(name="Released hours",x=["Monthly capacity"],y=[scenario_hours]))
    fig.add_trace(go.Bar(name="Redeployed hours",x=["Monthly capacity"],y=[redeployed_hours]))
    fig.update_layout(barmode="group",title="Monthly capacity released compared with capacity redeployed",yaxis_title="Hours per month")
    st.plotly_chart(fig,use_container_width=True)
    explain("Released hours are not headcount","Released hours estimate time freed; redeployed hours are the portion assumed to be used for other work. FTE-equivalent capacity converts hours using a 160-hour planning month.","One FTE-equivalent is a capacity unit, not a person or position. Annualised capacity value is an assumed labour-value translation.","Specify whether capacity supports growth, service, backlog, quality or avoided hiring. Recognise cash savings only when a cost is removed or avoided and Finance confirms it.")
    st.markdown("#### CHRO interpretation")
    st.write(f"Under these assumptions, the selected population could release approximately **{scenario_hours:,.0f} hours per month**, of which **{redeployed_hours:,.0f} hours** are assumed to be redeployed. That is approximately **{fte_capacity:,.1f} FTE-equivalents of capacity**, not a headcount reduction.")
    st.write(f"The model identifies **{target_reskill:,} employees** for a notional reskilling cohort, with an estimated programme investment of **${investment_usd:,.0f}** over a {horizon_months}-month planning horizon.")
    st.warning("Do not interpret FTE-equivalent capacity as roles to remove. Value should be realised through growth, service improvement, reduced backlog, quality, redeployment or avoided future hiring. Validate time studies, output quality, demand and finance assumptions before using these figures in a business case.")
    assumptions=pd.DataFrame([
        ["Target active AI adoption",adoption_target,"% of eligible workforce"],
        ["Productivity saving realised",productivity_realisation,"% of modelled gross hours"],
        ["Capacity redeployed",redeployment_rate,"% of released hours"],
        ["High-exposure reskilling participation",reskill_participation,"% of employees with 70%+ task exposure"],
        ["Reskilling investment per employee",f"${training_cost:,.0f}","USD"],
        ["Planning horizon",planning_horizon,"months"]
    ],columns=["assumption","value","unit"])
    st.download_button("Download scenario assumptions",assumptions.to_csv(index=False).encode("utf-8"),"scenario_assumptions.csv","text/csv")


elif page=="Workforce transformation":
    st.subheader("Workforce transformation engine")
    explain("Start here: what this workspace tells you","This model breaks job titles into activities and estimates which could be automated, AI-augmented or remain human-led. Automation reduces direct human effort; augmentation assists a person who remains accountable; human-led work relies on judgement, relationships or context. Use this to redesign work and build skills—not to select individuals for employment action.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    st.write("Translate modelled AI task potential into role redesign, skill transition priorities, reskilling cohorts and future workforce capacity. This is a planning model, not an employee-level employment decision tool.")
    role_view = role_tasks.groupby("job_title", as_index=False).agg(
        automation=("automation_potential_pct", "mean"),
        augmentation=("augmentation_potential_pct", "mean"),
        human_led=("human_led_share_pct", "mean"),
    )
    scoped_roles = emp.groupby("job_title", as_index=False).agg(
        employees=("employee_id", "count"),
        task_exposure=("ai_task_exposure_pct", "mean"),
        current_proficiency=("ai_proficiency_1_5", "mean"),
    )
    role_view = role_view.merge(scoped_roles, on="job_title", how="inner")
    role_view["transition_intensity"] = role_view.automation * 0.65 + role_view.augmentation * 0.35
    role_view["transition_pathway"] = role_view.apply(
        lambda x: "Redesign + reskill" if x.task_exposure >= 70 else ("Augment + build skills" if x.task_exposure >= 50 else "Human-led + AI enablement"), axis=1
    )
    role_view = role_view.sort_values("transition_intensity", ascending=False)
    role_view = role_view[role_view.job_title.isin(emp.job_title.unique())]
    total_people = int(role_view.employees.sum())
    high_change_roles = role_view[role_view.task_exposure >= 70]
    metric_row([
        ("Roles modelled", f"{len(role_view):,}", None),
        ("Employees represented", f"{total_people:,}", "Role-level aggregate"),
        ("High-change roles", f"{len(high_change_roles):,}", "70%+ task exposure"),
        ("Avg automation potential", f"{role_view.automation.mean():.1f}%", "Task mix estimate"),
    ])
    st.markdown("#### Role redesign and task composition")
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(px.bar(role_view.head(15), x="transition_intensity", y="job_title", orientation="h", color="transition_pathway", title="Role families with the highest modelled transition intensity"), use_container_width=True)
    with c2:
        task_mix = role_view[["automation", "augmentation", "human_led"]].mean().rename({"automation":"Automation","augmentation":"AI augmentation","human_led":"Human-led"}).reset_index()
        task_mix.columns = ["Task pathway", "Share"]
        st.plotly_chart(px.pie(task_mix, names="Task pathway", values="Share", title="Workforce task mix by future work pathway"), use_container_width=True)
    st.caption("Task potential is a modelled estimate based on role exposure and a common task library. It is not a prediction that a role or employee will be eliminated.")
    explain("Reading role transition and task composition","The role chart ranks job titles by transition intensity. The pie chart shows the average modelled split between automation, augmentation and human-led work.","A higher score means more task content may change; it does not mean a role disappears. Pathways are hypotheses, not decisions.","Run task workshops with employees and managers. Validate actual activities, quality standards, skills and controls before redesigning roles.")
    st.markdown("#### Role-level transition register")
    st.dataframe(role_view.rename(columns={
        "job_title":"Role", "employees":"Employees", "task_exposure":"Task exposure %",
        "automation":"Automation potential %", "augmentation":"AI augmentation %",
        "human_led":"Human-led share %", "transition_pathway":"Suggested pathway"
    }), use_container_width=True, hide_index=True)
    st.markdown("#### Reskilling and redeployment scenario")
    c1, c2, c3 = st.columns(3)
    with c1:
        exposure_threshold = st.slider("Exposure threshold for transition cohort", 50, 90, 70, 5, key="wt_threshold")
    with c2:
        participation = st.slider("Reskilling participation", 10, 100, 70, 5, key="wt_participation")
    with c3:
        redeployment = st.slider("Successful redeployment rate", 0, 100, 60, 5, key="wt_redeployment")
    cohort_roles = role_view[role_view.task_exposure >= exposure_threshold]
    cohort_employees = int(cohort_roles.employees.sum())
    reskill_people = int(round(cohort_employees * participation / 100))
    redeployed_people = int(round(reskill_people * redeployment / 100))
    avg_gap = float(cohort_roles.current_proficiency.mean()) if cohort_employees else 0
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Employees in transition roles", f"{cohort_employees:,}")
    c2.metric("Reskilling cohort", f"{reskill_people:,}")
    c3.metric("Potential redeployment cohort", f"{redeployed_people:,}")
    c4.metric("Current AI proficiency", f"{avg_gap:.2f}/5" if cohort_employees else "N/A")
    st.markdown("#### Capability priorities")
    explain("Understanding the reskilling scenario","The exposure threshold selects roles; participation estimates how many receive reskilling; redeployment estimates the share assumed to move into suitable work.","These are assumptions, not observed outcomes. Training does not guarantee readiness; placement depends on vacancies, skills, location and business demand.","Build role-specific pathways, assess before and after training, provide supported work experience and track placement and retention.")
    priority_skills = skills.groupby("skill", as_index=False).agg(
        demand=("demand_index", "mean"), supply=("supply_index", "mean"), gap=("gap_index", "mean")
    ).sort_values("gap", ascending=False)
    st.plotly_chart(px.bar(priority_skills.head(10), x="gap", y="skill", orientation="h", title="Priority skills required for workforce transition"), use_container_width=True)
    st.warning("The cohort is a role-level planning estimate, not a list of people to select for action. Validate task maps with role owners, involve employees and managers, assess adjacent skills, and make all employment decisions through separate fair and lawful human processes.")
    export = role_view.copy()
    export["reskilling_participation_pct"] = participation
    export["redeployment_rate_pct"] = redeployment
    export["exposure_threshold_pct"] = exposure_threshold
    st.download_button("Download role transition model", export.to_csv(index=False).encode("utf-8"), "role_transition_model.csv", "text/csv")


elif page=="Business & workforce planning":
    st.subheader("Business and workforce planning engine")
    explain("Start here: what this workspace tells you","This workspace connects project revenue, delivery cost, utilisation, capacity and future demand. Revenue growth is used as a proxy for delivery demand. Bench may not match demand by skill, location or timing. Validate pipeline, signed work, project timing, skills and availability before translating a modelled gap into a workforce plan.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    st.write("Connect project economics, delivery capacity, utilisation, AI productivity and workforce demand in a three-year planning model. Outputs are planning estimates, not company forecasts.")
    scoped_projects = projects if unit == "All" else projects[projects.business_unit == unit]
    monthly_revenue = float(scoped_projects.monthly_revenue_usd.sum())
    monthly_cost = float(scoped_projects.monthly_delivery_cost_usd.sum())
    billable_fte = float(scoped_projects.billable_headcount.sum())
    utilisation = float((scoped_projects.billable_headcount * scoped_projects.utilisation_pct).sum() / max(1, billable_fte))
    gross_margin = (monthly_revenue - monthly_cost) / max(1, monthly_revenue) * 100
    bench_fte = float(scoped_projects.bench_fte.sum())
    metric_row([
        ("Projects modelled", f"{len(scoped_projects):,}", None),
        ("Monthly revenue", f"${monthly_revenue/1000000:.2f}M", "Illustrative run rate"),
        ("Gross margin", f"{gross_margin:.1f}%", "Project portfolio"),
        ("Delivery utilisation", f"{utilisation:.1f}%", "Weighted by billable FTE"),
    ])
    metric_row([
        ("Billable workforce", f"{billable_fte:,.0f} FTE", None),
        ("Modelled bench", f"{bench_fte:,.1f} FTE", "Capacity not currently utilised"),
        ("Demand requirement", f"{scoped_projects.delivery_demand_fte.sum():,.1f} FTE", "Current delivery demand"),
        ("Monthly delivery cost", f"${monthly_cost/1000000:.2f}M", None),
    ])
    c1,c2=st.columns(2)
    with c1:
        project_scatter = px.scatter(scoped_projects, x="utilisation_pct", y="monthly_revenue_usd", size="billable_headcount", color="business_unit", hover_name="project_id", title="Project revenue run rate compared with delivery utilisation", labels={"monthly_revenue_usd":"Monthly revenue (USD)","utilisation_pct":"Delivery utilisation (%)"})
        project_scatter.update_yaxes(tickprefix="$", tickformat="~s")
        st.plotly_chart(project_scatter, use_container_width=True)
    with c2:
        bu_economics=scoped_projects.groupby("business_unit",as_index=False).agg(revenue=("monthly_revenue_usd","sum"),cost=("monthly_delivery_cost_usd","sum"),fte=("billable_headcount","sum"))
        bu_economics["margin_pct"]=(bu_economics.revenue-bu_economics.cost)/bu_economics.revenue*100
        st.plotly_chart(px.bar(bu_economics,x="business_unit",y="margin_pct",color="fte",title="Delivery gross margin by business unit"),use_container_width=True)
    explain("Reading project economics","The scatter compares project revenue with utilisation; larger bubbles mean more billable headcount. The margin chart compares revenue less delivery cost as a percentage of revenue.","High revenue with low utilisation or high utilisation with weak margin are prompts to investigate, not conclusions.","Review scope changes, staffing mix, subcontractor costs, pricing, project health and customer commitments with delivery and finance leaders.")
    st.markdown("#### Three-year operating scenario")
    c1,c2,c3=st.columns(3)
    with c1:
        annual_growth=st.slider("Annual revenue growth assumption",0,30,12,1,key="bp_growth")
        horizon=st.selectbox("Projection horizon",["12 months","24 months","36 months"],index=2,key="bp_horizon")
    with c2:
        productivity_gain=st.slider("AI productivity improvement on delivery effort",0,30,10,1,key="bp_productivity")
        realisation=st.slider("Productivity value realised through demand",0,100,60,5,key="bp_realisation")
    with c3:
        redeployment_rate=st.slider("Released capacity redeployed",0,100,70,5,key="bp_redeploy")
        hiring_buffer=st.slider("Additional capacity buffer",0,20,8,1,key="bp_buffer")
    years=int(horizon.split()[0])//12
    base_effort_fte=float(scoped_projects.delivery_demand_fte.sum())
    rows=[]
    for year in range(1,years+1):
        rev=monthly_revenue*((1+annual_growth/100)**year)
        demand_fte=base_effort_fte*((1+annual_growth/100)**year)
        productivity_fte=demand_fte*(productivity_gain/100)*(realisation/100)
        redeployed=productivity_fte*(redeployment_rate/100)
        net_demand=max(0,demand_fte-redeployed)
        required=net_demand*(1+hiring_buffer/100)
        available=billable_fte+bench_fte
        gap=max(0,required-available)
        surplus=max(0,available-required)
        rows.append({
            "year":year,"projected_monthly_revenue_usd":round(rev),
            "delivery_demand_fte":round(demand_fte,1),
            "modelled_productivity_capacity_fte":round(productivity_fte,1),
            "redeployed_capacity_fte":round(redeployed,1),
            "net_capacity_requirement_fte":round(required,1),
            "current_supply_plus_bench_fte":round(available,1),
            "indicative_capacity_gap_fte":round(gap,1),
            "indicative_capacity_surplus_fte":round(surplus,1),
        })
    projection=pd.DataFrame(rows)
    st.dataframe(projection,use_container_width=True,hide_index=True,column_config={"projected_monthly_revenue_usd":st.column_config.NumberColumn("Projected monthly revenue (USD)",format="$%.0f")})
    c1,c2=st.columns(2)
    with c1:
        st.plotly_chart(px.line(projection,x="year",y=["delivery_demand_fte","net_capacity_requirement_fte","current_supply_plus_bench_fte"],markers=True,title="Three-year delivery demand compared with available workforce capacity"),use_container_width=True)
    with c2:
        st.plotly_chart(px.bar(projection,x="year",y=["indicative_capacity_gap_fte","indicative_capacity_surplus_fte"],barmode="group",title="Projected workforce capacity gap or surplus"),use_container_width=True)
    explain("Interpreting the capacity projection","The line chart compares delivery demand, demand after modelled productivity and current supply plus bench. The gap/surplus chart compares requirement with assumed supply.","A gap suggests demand may exceed capacity; a surplus suggests the reverse. Neither is an automatic hiring or redundancy instruction. A nominal surplus can coexist with a shortage of a specific skill or location.","Validate pipeline, project dates, skill mix, redeployment readiness, attrition and sustainable utilisation before making workforce decisions.")
    st.markdown("#### Scenario comparison")
    scenarios=[
        ("Base", 5, 0, 0.0),
        ("Moderate AI", 12, 8, 0.55),
        ("Accelerated AI", 20, 18, 0.75),
    ]
    compare=[]
    for name,growth,productivity,redeploy in scenarios:
        final_demand=base_effort_fte*((1+growth/100)**years)
        capacity_saved=final_demand*(productivity/100)*redeploy
        requirement=max(0,final_demand-capacity_saved)*(1+hiring_buffer/100)
        compare.append({"scenario":name,"annual_growth_pct":growth,"productivity_gain_pct":productivity,"redeployment_assumption_pct":round(redeploy*100),"year_"+str(years)+"_capacity_requirement_fte":round(requirement,1),"capacity_gap_vs_current_fte":round(max(0,requirement-billable_fte-bench_fte),1)})
    compare_df=pd.DataFrame(compare)
    st.dataframe(compare_df,use_container_width=True,hide_index=True)
    st.download_button("Download three-year workforce plan",projection.to_csv(index=False).encode("utf-8"),"three_year_workforce_plan.csv","text/csv")
    st.download_button("Download scenario comparison",compare_df.to_csv(index=False).encode("utf-8"),"workforce_scenario_comparison.csv","text/csv")
    st.warning("This is a simplified capacity-planning model. Revenue growth is used as a proxy for delivery demand; role mix, project duration, pricing, contract terms, attrition, skills, location, ramp time and cash costs are not yet modelled in this version. A capacity gap is not automatically a hiring approval, and a surplus is not a redundancy recommendation.")

elif page=="HR function intelligence":
    st.subheader("Enterprise HR function architecture")
    explain(
        "Start here: inspect the complete HR operating model",
        "This workspace maps the full HR function from strategy and workforce planning through talent, rewards, employee relations, technology, analytics and exit. It is a function architecture and KPI catalogue; it does not imply that every source system is connected or every metric is currently measured.",
        "Coverage labels distinguish existing synthetic workspaces, partial synthetic proxies and function blueprints that need source-system integration.",
        "Use the selected function to identify its mandate, core processes, decision metrics and authoritative data sources."
    )
    coverage = pd.DataFrame([{
        "HR function": name,
        "Domain": item["domain"],
        "Coverage": item["coverage"],
        "KPI definitions": len(item["kpis"]),
    } for name,item in HR_FUNCTIONS.items()])
    c1,c2,c3=st.columns(3)
    c1.metric("HR functions mapped",len(HR_FUNCTIONS))
    c2.metric("KPI definitions catalogued",sum(len(x["kpis"]) for x in HR_FUNCTIONS.values()))
    c3.metric("Industry context",industry)
    st.markdown("### Function coverage map")
    st.dataframe(coverage,use_container_width=True,hide_index=True)
    selected_function=st.selectbox("Explore an HR function",list(HR_FUNCTIONS.keys()))
    detail=HR_FUNCTIONS[selected_function]
    st.markdown(f"### {selected_function}")
    st.caption(f'{detail["domain"]} · {detail["coverage"]}')
    st.write(detail["mandate"])
    left,right=st.columns(2)
    with left:
        st.markdown("#### Core processes")
        for process in detail["processes"]:
            st.markdown(f"- {process}")
    with right:
        st.markdown("#### Decision-grade KPIs")
        for kpi in detail["kpis"]:
            st.markdown(f"- {kpi}")
    st.markdown("#### Required source systems and evidence")
    st.write(" · ".join(detail["sources"]))
    st.info("A KPI listed here is a recommended measure, not a live result. Connect the named source systems, define ownership and denominators, validate data quality, and only then promote it to a measured dashboard metric.")
    st.markdown("### Recommended HR data foundation")
    st.write("Build a governed people data layer with effective-dated employee and position records, organisation hierarchy, lifecycle events, requisition-stage events, payroll facts, learning and skills observations, performance cycles, rewards, benefits, case histories, engagement results, mobility events and finance-approved cost/value records. Use pseudonymous keys, role-based access and purpose limitation.")
    st.download_button("Download HR function catalogue",coverage.to_csv(index=False).encode("utf-8"),file_name="enterprise_hr_function_coverage.csv",mime="text/csv")

elif page=="Admin: usage analytics":
    st.subheader("Dashboard usage analytics · Admin")
    st.write("Historical visits, anonymous unique visitors, workspace popularity and industry selection. HR records and employee-level data are not sent to this analytics service.")
    try:
        admin_password=str(st.secrets.get("admin",{}).get("password","")).strip()
    except Exception:
        admin_password=""
    if not admin_password:
        st.warning("Admin analytics is locked until an admin password is configured in Streamlit secrets. See ANALYTICS_SETUP.md.")
    else:
        entered=st.text_input("Admin password",type="password")
        if not hmac.compare_digest(entered,admin_password):
            st.info("Enter the configured admin password to view historical usage.")
        else:
            days=st.selectbox("Reporting period (days)",[7,30,90,365],index=1)
            result,error=get_usage_summary(days)
            if error:
                st.warning(error)
                st.markdown("Configure the PostHog project and server-side credentials as described in ANALYTICS_SETUP.md.")
            else:
                summary=result["summary"][0] if result["summary"] else [0,0,0]
                a,b,c=st.columns(3)
                a.metric("Dashboard views",f"{int(summary[0]):,}")
                b.metric("Unique visitors",f"{int(summary[1]):,}")
                c.metric("Workspace views",f"{int(summary[2]):,}")
                daily=pd.DataFrame(result["daily"],columns=["Date","Views","Visitors"])
                if not daily.empty:
                    daily["Date"]=pd.to_datetime(daily["Date"])
                    st.markdown("### Historical traffic")
                    st.line_chart(daily.set_index("Date")[["Views","Visitors"]])
                workspaces=pd.DataFrame(result["workspace"],columns=["Workspace","Views"])
                industries=pd.DataFrame(result["industry"],columns=["Industry","Views"])
                x,y=st.columns(2)
                with x:
                    st.markdown("### Most viewed workspaces")
                    st.dataframe(workspaces,use_container_width=True,hide_index=True)
                with y:
                    st.markdown("### Visits by industry")
                    st.dataframe(industries,use_container_width=True,hide_index=True)
                st.caption("Visitors are anonymous browser identifiers, not verified people. Counts depend on analytics consent, browser storage and tracking configuration.")

else:
    st.subheader("Data architecture & model transparency")
    explain("Start here: what this workspace tells you","This is the evidence room behind the charts. Each dataset has a different row meaning (its “grain”): one row per employee, project, requisition or AI workflow. Joining different grains carelessly can duplicate counts. Use this workspace to trace figures back to their model records and assumptions.","Use the chart-specific notes below to understand patterns and limitations.","Translate observations into a named owner, a measurable next step and a review date.")
    st.write("Inspect the model’s underlying workforce, operating, financial and AI portfolio datasets. Each table exposes its record grain, definitions and assumptions for review.")
    datasets={"employees":employees,"ai_adoption_trend":trend,"ai_use_cases":usecases,"requisitions":reqs,"hr_operations":hr_ops,"skills_gap":skills,"ai_risk_register":risks,"role_task_architecture":role_tasks,"projects":projects}
    currency_columns = {
        "employees": {"annual_salary_usd": st.column_config.NumberColumn("Annual salary (USD)", format="$%.0f")},
        "ai_adoption_trend": {"modelled_savings_usd": st.column_config.NumberColumn("Modelled value (USD)", format="$%.0f"), "ai_spend_usd": st.column_config.NumberColumn("AI spend (USD)", format="$%.0f")},
        "ai_use_cases": {"annualized_capacity_value_usd": st.column_config.NumberColumn("Annualised capacity value (USD)", format="$%.0f"), "annual_ai_cost_usd": st.column_config.NumberColumn("Annual AI run cost (USD)", format="$%.0f")},
        "hr_operations": {"cost_per_case_usd": st.column_config.NumberColumn("Cost per case (USD)", format="$%.2f")},
        "projects": {"monthly_revenue_usd": st.column_config.NumberColumn("Monthly revenue (USD)", format="$%.0f"), "monthly_delivery_cost_usd": st.column_config.NumberColumn("Monthly delivery cost (USD)", format="$%.0f")},
    }
    for name,df in datasets.items():
        with st.expander(f"{name} · {len(df):,} rows"):
            st.dataframe(df.head(250),use_container_width=True,hide_index=True,column_config=currency_columns.get(name,{}))
            st.download_button(f"Download {name}.csv",df.to_csv(index=False).encode("utf-8"),f"{name}.csv","text/csv",key=f"dl_{name}")
    st.markdown("#### Data model and definitions")
    st.markdown("""- **Employee grain:** one row per workforce record; role, level, location, compensation, exposure, proficiency and training.
- **Use-case grain:** one row per AI workflow; volume, adoption, time reduction, released capacity, cost and risk.
- **Recruitment grain:** one row per requisition; sourcing funnel, recruiter, ageing and AI assistance.
- **HR operations grain:** one row per service process; volume, SLA, cycle time and automation.
- **Governance grain:** one row per risk; severity, status, ownership and human oversight.""")
    st.caption("The dataset is generated locally from a fixed model seed. No live employee records are collected or transmitted.")
    st.markdown("#### Plain-language glossary")
    with st.expander("Open the glossary of common dashboard terms"):
        st.markdown("""
        - **AI adoption:** Day-to-day use of an AI tool; access alone is not adoption.
        - **Task exposure:** Estimate of work content AI may affect; not job-loss risk.
        - **Automation:** Technology performs a task with less direct human effort.
        - **Augmentation:** AI assists a person who retains judgement and accountability.
        - **Capacity released:** Time estimated to be freed; not automatically cash savings.
        - **Redeployment:** Using released capacity for other valuable work.
        - **FTE equivalent:** Standardised capacity unit; this model uses 160 hours per month.
        - **Utilisation:** Share of available capacity used on billable or productive work.
        - **Bench:** Capacity not currently assigned to billable work; skills and timing still matter.
        - **SLA:** Service-level agreement, such as a response or resolution target.
        - **Gross margin:** Revenue less direct delivery cost as a percentage of revenue; not net profit.
        - **ROI:** Return on investment, requiring validated benefits and all relevant costs.
        - **Human oversight:** Qualified human review or approval where accountability or risk requires it.
        """)

st.divider()
st.caption("Enterprise AI Transformation Intelligence · Executive decision support · USD financial model · Synthetic planning dataset · Not for individual employment decisions.")
