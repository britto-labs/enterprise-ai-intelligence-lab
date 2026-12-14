import json
from datetime import datetime
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.pipeline import (
    refresh_all, load_country_data, load_eurostat_data,
    load_world_bank_data, load_source_log,
)

st.set_page_config(page_title="Enterprise AI Intelligence Lab", page_icon="🧭", layout="wide")
st.title("🧭 Enterprise AI Intelligence Lab")
st.caption("Evidence-led intelligence on AI adoption, workforce exposure, industry transformation and enterprise readiness.")
st.info("Public indicators describe countries, enterprises or surveyed populations. They are not measurements of any individual company's AI adoption, productivity or ROI.")

with st.sidebar:
    st.header("Control centre")
    page = st.radio("Workspace", [
        "Executive overview", "Global AI landscape", "Industry intelligence",
        "Workforce & readiness", "Automation & economics", "Data explorer", "Source monitor"
    ])
    st.divider()
    if st.button("↻ Refresh public data", use_container_width=True):
        with st.spinner("Fetching registered public datasets…"):
            result = refresh_all()
        st.success(f"Refresh complete: {result.get('success', 0)} successful, {result.get('failed', 0)} failed.")
        st.json(result)
    st.caption("Refresh is on-demand in this prototype. A weekly GitHub Actions workflow is included.")

countries = load_country_data()
eurostat = load_eurostat_data()
world_bank = load_world_bank_data()
source_log = load_source_log()

if countries.empty and eurostat.empty and world_bank.empty:
    with st.spinner("First run: loading public datasets…"):
        refresh_all()
    countries = load_country_data()
    eurostat = load_eurostat_data()
    world_bank = load_world_bank_data()
    source_log = load_source_log()

def metric(label, value, help_text=None):
    st.metric(label, value, help=help_text)

if page == "Executive overview":
    st.subheader("Executive overview")
    if countries.empty:
        st.warning("No country snapshot found yet. Select Refresh public data in the sidebar.")
    else:
        india = countries[countries["name_en"].eq("India")]
        c1, c2, c3, c4 = st.columns(4)
        metric("Countries covered", f"{len(countries):,}")
        metric("India labour force", f"{india['labour_force'].iloc[0]/1e6:.1f}M" if not india.empty and pd.notna(india["labour_force"].iloc[0]) else "—")
        metric("India AI-exposed jobs estimate", f"{india['exposed_jobs'].iloc[0]/1e6:.1f}M" if not india.empty and pd.notna(india["exposed_jobs"].iloc[0]) else "—", "Exposure is not job loss or displacement.")
        metric("Countries with enterprise AI adoption data", f"{countries['eurostat_ai_adoption_pct'].notna().sum():,}")
        st.markdown("### Global context")
        left, right = st.columns(2)
        with left:
            d = countries.dropna(subset=["aipi"]).sort_values("aipi", ascending=False).head(15)
            if not d.empty:
                st.plotly_chart(px.bar(d, x="aipi", y="name_en", orientation="h", title="AI Preparedness Index — selected top 15", labels={"aipi":"Index (0–1)","name_en":"Country"}), use_container_width=True)
        with right:
            d = countries.dropna(subset=["exposed_jobs"]).nlargest(15, "exposed_jobs")
            if not d.empty:
                st.plotly_chart(px.bar(d, x="exposed_jobs", y="name_en", orientation="h", title="Estimated jobs exposed to AI — top 15", labels={"exposed_jobs":"Estimated jobs","name_en":"Country"}), use_container_width=True)
        st.caption("Source values retain their original publication date and methodology. Exposure estimates are not job-loss forecasts.")
    st.markdown("### Enterprise dashboard readiness")
    st.write("Company-level investment, workflow automation, employee capability, culture and realized productivity are not generally available in public country datasets. Use the company-input template and assessment module to add verified internal evidence.")

elif page == "Global AI landscape":
    st.subheader("Global AI landscape")
    if countries.empty:
        st.warning("Refresh public data to load the country dataset.")
    else:
        regions = ["All"] + sorted(countries["region"].dropna().unique().tolist())
        region = st.selectbox("Region", regions)
        d = countries if region == "All" else countries[countries["region"] == region]
        st.dataframe(d[["name_en","region","income","aipi","exposure_pct","exposed_jobs","internet_users_pct","eurostat_ai_adoption_pct","eurostat_year"]].sort_values("exposed_jobs", ascending=False), use_container_width=True, hide_index=True)
        x = st.selectbox("X axis", ["aipi","internet_users_pct","gdp_per_capita_usd","exposure_pct"])
        y = st.selectbox("Y axis", ["exposure_pct","aipi","internet_users_pct","gdp_per_capita_usd"], index=0)
        plot = d.dropna(subset=[x,y])
        if not plot.empty:
            st.plotly_chart(px.scatter(plot, x=x, y=y, size="labour_force", color="region", hover_name="name_en", title=f"{y} vs {x}"), use_container_width=True)

elif page == "Industry intelligence":
    st.subheader("Industry intelligence")
    st.markdown("### Public enterprise AI adoption by economic activity")
    if eurostat.empty:
        st.warning("Eurostat industry series has not been loaded. Use Refresh public data.")
    else:
        if "geo" in eurostat.columns:
            geos = ["All"] + sorted(eurostat["geo"].dropna().unique().tolist())
            geo = st.selectbox("Country / geography", geos)
            if geo != "All":
                eurostat = eurostat[eurostat["geo"] == geo]
        st.dataframe(eurostat, use_container_width=True, hide_index=True)
    st.markdown("### IT services, consulting, staffing and recruitment")
    st.warning("Comparable public AI adoption measures for staffing/recruitment and IT consulting are not consistently available across countries. Do not infer sector-specific adoption from broad services aggregates.")
    st.write("The next research layer should map NACE/NAICS industry classifications to official business ICT surveys, then add clearly labelled industry surveys from recruitment and professional-services associations.")
    st.dataframe(pd.DataFrame([
        ["IT services","Software development, infrastructure, managed services","Engineering cycle time; defect escape; delivery margin; AI-assisted work share"],
        ["IT consulting","Technology and management advisory","Consultant utilization; project margin; proposal cycle time; AI-enabled revenue"],
        ["Staffing","Permanent, contract and contingent workforce","Placements/recruiter; time-to-submit; gross profit/recruiter; redeployment"],
        ["Recruitment","Internal TA, RPO and executive search","Time-to-fill; quality-of-hire; candidate experience; screening precision"],
    ], columns=["Industry","Scope","Company KPIs to collect"]), use_container_width=True, hide_index=True)

elif page == "Workforce & readiness":
    st.subheader("Workforce capability & enterprise readiness")
    st.write("Record an organization's readiness. Scores are user-entered assessments, not inferred from public macro data.")
    dimensions = ["Strategic readiness","Leadership readiness","Workforce readiness","Cultural readiness","Data readiness","Technology readiness","Process readiness","Governance readiness"]
    scores = {}
    cols = st.columns(2)
    for i, dim in enumerate(dimensions):
        with cols[i % 2]:
            scores[dim] = st.slider(dim, 1, 5, 3, help="1 = initial; 2 = emerging; 3 = developing; 4 = advanced; 5 = optimized.")
    overall = sum(scores.values()) / len(scores)
    st.metric("Assessed AI readiness", f"{overall:.2f} / 5")
    st.plotly_chart(px.bar(pd.DataFrame({"Dimension":list(scores.keys()),"Score":list(scores.values())}), x="Score", y="Dimension", orientation="h", range_x=[0,5], title="Enterprise AI readiness assessment"), use_container_width=True)
    st.download_button("Download assessment as CSV", pd.DataFrame([{"dimension":k,"score":v,"assessment_date":datetime.now().date().isoformat()} for k,v in scores.items()]).to_csv(index=False), "ai_readiness_assessment.csv", "text/csv")
    st.caption("This is a first-pass instrument. Formal use requires evidence standards, assessors, scoring rubrics and calibration.")

elif page == "Automation & economics":
    st.subheader("Automation, productivity & AI economics")
    st.write("Public datasets rarely disclose company-level AI spend, automation throughput, task time saved or realized savings. Enter measured company figures here; blanks are preferable to fabricated benchmarks.")
    a, b, c = st.columns(3)
    with a:
        investment = st.number_input("AI investment (currency units)", min_value=0.0, value=0.0)
        benefit = st.number_input("Verified attributable benefits", min_value=0.0, value=0.0)
    with b:
        eligible = st.number_input("Eligible workflows", min_value=0, value=0, step=1)
        automated = st.number_input("AI-enabled workflows", min_value=0, value=0, step=1)
    with c:
        baseline_hours = st.number_input("Baseline hours for comparable output", min_value=0.0, value=0.0)
        actual_hours = st.number_input("Current hours for comparable output", min_value=0.0, value=0.0)
    roi = ((benefit-investment)/investment*100) if investment else None
    coverage = automated/eligible*100 if eligible else None
    saved = baseline_hours-actual_hours
    m1, m2, m3 = st.columns(3)
    m1.metric("Net ROI", f"{roi:.1f}%" if roi is not None else "—")
    m2.metric("Workflow coverage", f"{coverage:.1f}%" if coverage is not None else "—")
    m3.metric("Hours released", f"{saved:,.1f}" if baseline_hours or actual_hours else "—")
    st.caption("ROI requires attributable benefits net of implementation and operating costs. Hours released are not cash savings.")
    template = pd.DataFrame(columns=["period","business_unit","workflow","eligible_workflows","ai_enabled_workflows","baseline_hours","actual_hours","ai_cost","verified_benefit","source_evidence","owner"])
    st.download_button("Download company KPI input template", template.to_csv(index=False), "company_ai_kpi_template.csv", "text/csv")

elif page == "Data explorer":
    st.subheader("Data explorer")
    tab1, tab2, tab3 = st.tabs(["Country dataset","Eurostat dataset","World Bank indicators"])
    with tab1:
        if not countries.empty:
            st.dataframe(countries, use_container_width=True, hide_index=True)
            st.download_button("Download country data CSV", countries.to_csv(index=False), "ai_jobs_countries.csv", "text/csv")
        else:
            st.info("No country data loaded.")
    with tab2:
        if not eurostat.empty:
            st.dataframe(eurostat, use_container_width=True, hide_index=True)
            st.download_button("Download Eurostat CSV", eurostat.to_csv(index=False), "eurostat_ai_adoption.csv", "text/csv")
        else:
            st.info("No Eurostat data loaded.")
    with tab3:
        if not world_bank.empty:
            st.dataframe(world_bank, use_container_width=True, hide_index=True)
            st.download_button("Download World Bank CSV", world_bank.to_csv(index=False), "world_bank_indicators.csv", "text/csv")
            choices = sorted(world_bank["indicator_label"].dropna().unique().tolist())
            selected = st.selectbox("Indicator", choices)
            w = world_bank[world_bank["indicator_label"] == selected].copy()
            w["value"] = pd.to_numeric(w["value"], errors="coerce")
            w["date"] = pd.to_numeric(w["date"], errors="coerce")
            countries_pick = st.multiselect("Countries", sorted(w["country"].dropna().unique().tolist()), default=["India"] if "India" in w["country"].values else [])
            if countries_pick:
                w = w[w["country"].isin(countries_pick)]
            st.plotly_chart(px.line(w.dropna(subset=["value","date"]), x="date", y="value", color="country", markers=True, title=selected), use_container_width=True)
        else:
            st.info("No World Bank data loaded.")

elif page == "Source monitor":
    st.subheader("Source monitor & provenance")
    if source_log.empty:
        st.info("No refresh log yet. Run a data refresh.")
    else:
        st.dataframe(source_log.sort_values("retrieved_at", ascending=False), use_container_width=True, hide_index=True)
    st.markdown("### Registered sources")
    st.dataframe(pd.DataFrame([
        ["AI Jobs Observatory","187-country AI/jobs dataset","JSON","Weekly publisher update","CC BY 4.0","https://aijobsobservatory.com/en/data/"],
        ["Eurostat","AI by NACE activity (isoc_eb_ain2)","Statistics API / JSON-stat","Eurostat updates","Reuse with attribution","https://ec.europa.eu/eurostat/databrowser/view/isoc_eb_ain2/default/table?lang=en"],
        ["World Bank","WDI labour force, GDP per capita, internet, services employment, unemployment and ICT exports","JSON API","Indicator-dependent","CC BY 4.0","https://datahelpdesk.worldbank.org/knowledgebase/articles/889392"],
    ], columns=["Publisher","Dataset","Format","Cadence","Reuse","Source"]), use_container_width=True, hide_index=True)
