from streamlit.testing.v1 import AppTest

WORKSPACES = [
    "Executive scorecard",
    "Enterprise value realisation",
    "Workforce intelligence",
    "Talent acquisition",
    "HR operations",
    "Productivity & economics",
    "Adoption & governance",
    "Strategic scenario planning",
    "Workforce transformation",
    "Business & workforce planning",
    "Data architecture",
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
