"""Synthetic industry archetypes for the Enterprise AI Transformation Intelligence dashboard.

All figures are illustrative calibration assumptions, not external benchmarks.
"""
import random
import pandas as pd

INDUSTRY_PROFILES = {
"IT & Business Services": {
"departments":["Application Engineering","Cloud & Platform Operations","Data & AI","Cybersecurity","Consulting & Transformation","Talent & Delivery Operations","Customer Support","Corporate Functions"],
"roles":["Software Engineer","Cloud Engineer","Data Engineer","AI Engineer","Cybersecurity Analyst","Business Consultant","Project Manager","Service Desk Analyst","Technical Recruiter","HR Business Partner","Finance Analyst","Sales Executive"],
"units":["Technology Delivery","Consulting","Managed Services","Talent Solutions"],
"workflows":["Code generation & review","Test automation","Cloud incident triage","Knowledge search","Proposal drafting","Candidate sourcing","Recruiter call summaries","Service desk resolution","Employee query resolution","Invoice processing","Sales research","Learning recommendations","Security alert triage","Project status reporting","Requirements analysis"],
"processes":["Service desk requests","Incident management","Change management","Software testing","Project reporting","Recruitment operations","Employee queries","Payroll corrections"],
"services":["Application development","Cloud & infrastructure","Data & AI services","Cybersecurity","IT consulting","Managed services","Staffing & RPO"],
"skills":["Generative AI","Python","Cloud architecture","Data engineering","Cybersecurity","DevSecOps","Platform engineering","Prompt engineering","Solution architecture","Agile delivery","AI governance","Client consulting"],
"risks":["Customer data exposure","IP / code ownership","Unapproved public GenAI use","Secure code vulnerabilities","Model output quality drift","Cloud access misconfiguration","Client confidentiality breach","Third-party model dependency","Bias in recruitment screening","Inadequate human review"],
"salary":1.0,"exposure":1.0,"cost":1.0,"rate":72,"case_cost":(4,18),"automation":(.25,.88)},
"Manufacturing": {
"departments":["Production Operations","Quality & Reliability","Supply Chain & Procurement","Plant Engineering & Maintenance","Product Design & Engineering","EHS & Compliance","Sales & Customer Service","Corporate Functions"],
"roles":["Production Operator","Quality Engineer","Maintenance Technician","Industrial Engineer","Supply Chain Planner","Procurement Specialist","EHS Specialist","Manufacturing Engineer","Production Supervisor","Warehouse Associate","Plant Manager","HR Business Partner"],
"units":["Plant Operations","Engineering & Quality","Supply Chain","Commercial & Service"],
"workflows":["Predictive maintenance alerts","Visual quality inspection","Production schedule optimisation","Demand forecasting","Supplier risk analysis","Work instruction search","Inventory replenishment","Engineering change review","Safety incident reporting","Energy consumption analysis","Purchase order processing","Employee query resolution","Training content generation","Warranty claim triage","Shift handover summaries"],
"processes":["Production support requests","Quality deviation handling","Maintenance work orders","Supplier onboarding","Procurement requests","Safety incident administration","Shift scheduling","Employee queries"],
"services":["Discrete manufacturing","Process manufacturing","Industrial engineering","Plant maintenance","Quality operations","Supply chain services","After-sales service"],
"skills":["Industrial automation","Robotics","Predictive maintenance","Quality engineering","Lean operations","Supply chain analytics","PLC / controls","Digital twin","Computer vision","EHS compliance","Data literacy","AI governance"],
"risks":["Worker safety and machine interaction","Quality escape / defect detection","Production downtime","OT / IT cybersecurity","Supplier data integrity","Product traceability failure","Model drift on inspection lines","Unsafe maintenance recommendation","Environmental compliance breach","Inadequate human sign-off"],
"salary":.82,"exposure":.78,"cost":.92,"rate":48,"case_cost":(5,24),"automation":(.12,.72)},
"Retail & Consumer": {
"departments":["Store Operations","Merchandising & Category Management","Supply Chain & Fulfilment","E-commerce & Digital","Customer Experience","Marketing & Loyalty","Loss Prevention","Corporate Functions"],
"roles":["Store Associate","Store Manager","Category Manager","Demand Planner","Inventory Analyst","E-commerce Specialist","Customer Service Agent","Digital Marketing Analyst","Merchandising Planner","Warehouse Associate","Loss Prevention Analyst","HR Business Partner"],
"units":["Store Operations","Merchandising","Supply Chain & Fulfilment","Digital Commerce"],
"workflows":["Demand forecasting","Personalised product recommendations","Product content generation","Customer service response drafting","Returns triage","Inventory replenishment","Promotion optimisation","Store labour scheduling","Supplier performance analysis","Loyalty segmentation","Fraud and loss detection","Price and markdown optimisation","Recruitment screening support","Invoice matching","Workforce knowledge search"],
"processes":["Customer service cases","Returns and refunds","Store workforce scheduling","Inventory queries","Supplier onboarding","Product content updates","Recruitment coordination","Employee queries"],
"services":["Stores","Digital commerce","Merchandising","Distribution & fulfilment","Customer care","Loyalty & marketing","Private label operations"],
"skills":["Demand forecasting","Merchandising analytics","Inventory optimisation","Customer analytics","Digital marketing","E-commerce operations","Supply chain planning","Retail media","Fraud analytics","Customer experience design","Workforce scheduling","AI governance"],
"risks":["Customer privacy / profiling","Pricing and promotion fairness","Inventory forecast error","Product content hallucination","Fraud model false positives","Supplier data quality","Customer service misinformation","Workforce scheduling bias","Payment data exposure","Brand and reputation damage"],
"salary":.68,"exposure":.88,"cost":.78,"rate":34,"case_cost":(1.5,9),"automation":(.18,.84)},
"Healthcare": {
"departments":["Clinical Operations","Nursing & Allied Health","Revenue Cycle & Administration","Diagnostics & Laboratory","Pharmacy & Medication Services","Digital Health & IT","Patient Experience","Corporate Functions"],
"roles":["Registered Nurse","Clinical Operations Manager","Medical Laboratory Technologist","Radiology Technologist","Pharmacist","Medical Coder","Patient Access Representative","Revenue Cycle Analyst","Clinical Informatics Specialist","Healthcare Data Analyst","Care Coordinator","HR Business Partner"],
"units":["Clinical Services","Diagnostics & Pharmacy","Revenue Cycle","Digital Health"],
"workflows":["Clinical documentation assistance","Medical coding support","Prior authorisation review","Patient appointment coordination","Diagnostic image triage","Discharge summary drafting","Revenue cycle denial analysis","Pharmacy inventory forecasting","Clinical knowledge search","Patient query routing","Staff rostering","Claims processing","Quality reporting","Care pathway analytics","Employee query resolution"],
"processes":["Patient access requests","Clinical documentation support","Medical coding and billing","Prior authorisation","Claims and denials","Laboratory administration","Staff scheduling","Employee queries"],
"services":["Acute and inpatient care","Ambulatory services","Diagnostics and laboratories","Pharmacy services","Revenue cycle management","Digital health","Patient support services"],
"skills":["Clinical informatics","Health data analytics","Medical coding","Clinical quality","Patient safety","Care coordination","Interoperability","Privacy and security","AI model validation","Digital health operations","Revenue cycle","AI governance"],
"risks":["Patient safety / clinical harm","Protected health information exposure","Clinical model bias","Diagnostic model drift","Unsafe clinical recommendation","Inadequate clinician oversight","Consent and secondary data use","Medical device compliance","Incorrect coding or claims","Third-party health data transfer"],
"salary":1.08,"exposure":.72,"cost":1.22,"rate":58,"case_cost":(6,32),"automation":(.10,.66)}
}

def apply_industry_profile(dataset, industry, seed=42):
    employees,trend,usecases,reqs,hr_ops,skills,risks,role_tasks,projects=dataset
    p=INDUSTRY_PROFILES[industry]
    rng=random.Random(seed+list(INDUSTRY_PROFILES).index(industry)*101)
    def picks(items,n): return [rng.choice(items) for _ in range(n)]
    employees=employees.copy()
    employees["department"]=picks(p["departments"],len(employees))
    employees["job_title"]=picks(p["roles"],len(employees))
    employees["business_unit"]=picks(p["units"],len(employees))
    employees["annual_salary_usd"]=(employees["annual_salary_usd"]*p["salary"]).round(0)
    employees["ai_task_exposure_pct"]=(employees["ai_task_exposure_pct"]*p["exposure"]).clip(10,95).round(0)
    employees["critical_skill_gap"]=picks(p["skills"]+["None","None"],len(employees))
    usecases=usecases.copy()
    usecases["use_case"]=p["workflows"]
    usecases["function"]=picks(p["departments"],len(usecases))
    usecases["owner"]=usecases["function"]
    usecases["hours_released_month"]=(usecases["hours_released_month"]*p["exposure"]).round(1)
    usecases["annualized_capacity_value_usd"]=(usecases["hours_released_month"]*12*p["rate"]).round(0)
    usecases["annual_ai_cost_usd"]=(usecases["annual_ai_cost_usd"]*p["cost"]).round(0)
    reqs=reqs.copy()
    reqs["business_unit"]=picks(p["units"],len(reqs))
    reqs["department"]=picks(p["departments"],len(reqs))
    reqs["job_title"]=picks(p["roles"],len(reqs))
    hr_ops=hr_ops.copy()
    hr_ops["process"]=p["processes"]
    hr_ops["owner"]="People Operations"
    hr_ops["cost_per_case_usd"]=[round(rng.uniform(*p["case_cost"]),2) for _ in range(len(hr_ops))]
    hr_ops["ai_automation_pct"]=[round(rng.uniform(*p["automation"])*100,1) for _ in range(len(hr_ops))]
    skills=skills.copy()
    skills["department"]=picks(p["departments"],len(skills))
    skills["skill"]=[p["skills"][i%len(p["skills"])] for i in range(len(skills))]
    skills["demand_index"]=[rng.randint(45,92) for _ in range(len(skills))]
    skills["supply_index"]=[rng.randint(25,88) for _ in range(len(skills))]
    skills["gap_index"]=(skills["demand_index"]-skills["supply_index"]).clip(lower=0)
    risks=risks.copy()
    risks["risk"]=p["risks"]
    risks["category"]="Industry-specific operational"
    projects=projects.copy()
    projects["business_unit"]=picks(p["units"],len(projects))
    projects["service_line"]=picks(p["services"],len(projects))
    projects["monthly_revenue_usd"]=(projects["monthly_revenue_usd"]*p["salary"]).round(0)
    projects["monthly_delivery_cost_usd"]=(projects["monthly_delivery_cost_usd"]*p["salary"]).round(0)
    task_defs=[("Information synthesis",.62,.22),("Routine administration",.72,.12),("Analysis and decision support",.34,.42),("Customer / patient / operator interaction",.12,.40),("Judgement, safety and accountability",.05,.18)]
    role_tasks=pd.DataFrame([{"job_title":role,"task":task,"task_time_share_pct":20,
      "automation_potential_pct":round(auto*p["exposure"]*100,1),"augmentation_potential_pct":round(aug*100,1),
      "human_led_share_pct":round(max(0,100-auto*p["exposure"]*100-aug*100),1),
      "employees_in_role":int((employees.job_title==role).sum()),
      "role_exposure_pct":round(float(employees.loc[employees.job_title==role,"ai_task_exposure_pct"].mean() or 0),1)}
      for role in p["roles"] for task,auto,aug in task_defs])
    return employees,trend,usecases,reqs,hr_ops,skills,risks,role_tasks,projects
