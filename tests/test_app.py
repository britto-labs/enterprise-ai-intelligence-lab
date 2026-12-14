from streamlit.testing.v1 import AppTest
import pandas as pd

WORKSPACES = [
    "Executive scorecard",
    "Enterprise value realisation",
    "Workforce intelligence",
    "Talent acquisition",
    "HR operations",
    "HR function intelligence",
    "Productivity & economics",
    "Adoption & governance",
    "Strategic scenario planning",
    "Workforce transformation",
    "Business & workforce planning",
    "Data architecture",
    "Admin: usage analytics",
]

def test_app_renders_without_exceptions():
    app = AppTest.from_file("../app.py").run(timeout=90)
    assert not app.exception, [e.message for e in app.exception]
    assert any("Enterprise AI Transformation Intelligence" in item.value for item in app.title)

def test_all_chro_workspaces_render_without_exceptions():
    app = AppTest.from_file("../app.py").run(timeout=90)
    assert not app.exception, [e.message for e in app.exception]
    for workspace in WORKSPACES:
        app.radio[0].set_value(workspace).run(timeout=90)
        assert not app.exception, f"{workspace}: {[e.message for e in app.exception]}"

def test_enterprise_value_workspace_exposes_evidence_guardrails():
    app = AppTest.from_file("../app.py").run(timeout=90)
    app.radio[0].set_value("Enterprise value realisation").run(timeout=90)
    assert not app.exception, [e.message for e in app.exception]
    assert any("No initiative in this synthetic model is measured" in item.value for item in app.warning)
    rendered = " ".join([x.value for x in app.markdown])
    assert "Finance-grade benefit record" in rendered

def test_industry_profiles_are_distinct_and_complete():
    from industry_profiles import INDUSTRY_PROFILES, apply_industry_profile

    # Keep this unit test independent of app.py, whose Streamlit script is
    # intentionally executed by AppTest rather than imported as a module.
    employees = pd.DataFrame({
        "annual_salary_usd": [80000.0] * 1200,
        "ai_task_exposure_pct": [60.0] * 1200,
        "job_title": ["Baseline role"] * 1200,
    })
    trend = pd.DataFrame({"month": pd.date_range("2026-01-01", periods=12, freq="MS")})
    usecases = pd.DataFrame({
        "hours_released_month": [100.0] * 15,
        "annualized_capacity_value_usd": [50000.0] * 15,
        "annual_ai_cost_usd": [10000.0] * 15,
    })
    reqs = pd.DataFrame(index=range(180))
    hr_ops = pd.DataFrame({
        "cost_per_case_usd": [5.0] * 8,
        "ai_automation_pct": [40.0] * 8,
    })
    skills = pd.DataFrame(index=range(48))
    risks = pd.DataFrame({"risk": [f"Baseline risk {i}" for i in range(10)]})
    role_tasks = pd.DataFrame()
    projects = pd.DataFrame({
        "monthly_revenue_usd": [100000.0] * 90,
        "monthly_delivery_cost_usd": [75000.0] * 90,
    })
    base = (employees, trend, usecases, reqs, hr_ops, skills, risks, role_tasks, projects)

    department_signatures = set()
    for industry in INDUSTRY_PROFILES:
        employees_i, trend_i, usecases_i, reqs_i, hr_ops_i, skills_i, risks_i, role_tasks_i, projects_i = apply_industry_profile(base, industry)
        assert len(employees_i) == 1200
        assert employees_i.job_title.nunique() > 1
        assert usecases_i.use_case.nunique() == 15
        assert len(hr_ops_i) == 8
        assert risks_i.risk.nunique() == 10
        assert set(employees_i.department.unique()).issubset(set(INDUSTRY_PROFILES[industry]["departments"]))
        department_signatures.add(tuple(sorted(employees_i.department.unique())))
    assert len(department_signatures) == 4

def test_hr_function_catalog_covers_enterprise_hr_domains():
    from hr_function_catalog import HR_FUNCTIONS
    required = {
        "HR strategy, governance & operating model",
        "Workforce planning & analytics",
        "Organisation design & job architecture",
        "Talent acquisition & recruitment",
        "Onboarding & employee integration",
        "HR operations & shared services",
        "Payroll & time administration",
        "Total rewards & compensation",
        "Benefits & wellbeing",
        "Performance & goal management",
        "Learning, development & capability",
        "Talent management & succession",
        "Career, internal mobility & redeployment",
        "Employee experience, engagement & culture",
        "Employee relations & workplace investigations",
        "Diversity, equity, inclusion & belonging",
        "HR compliance, labour relations & policy",
        "HR technology, HRIS & digital employee experience",
        "People analytics & insights",
        "Offboarding, separation & alumni",
        "Global mobility & immigration",
        "Contingent workforce & vendor management",
        "HR business partnering & change",
    }
    assert required.issubset(HR_FUNCTIONS)
    assert len(HR_FUNCTIONS) >= 23
    for name, item in HR_FUNCTIONS.items():
        assert item["mandate"]
        assert len(item["processes"]) >= 4
        assert len(item["kpis"]) >= 4
        assert len(item["sources"]) >= 3

def test_hr_function_workspace_renders_without_exceptions():
    app = AppTest.from_file("../app.py").run(timeout=90)
    app.radio[0].set_value("HR function intelligence").run(timeout=90)
    assert not app.exception, [e.message for e in app.exception]
    rendered = " ".join([x.value for x in app.markdown])
    assert "complete HR operating model" in rendered
