import pandas as pd
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="LeineTech GmbH — ESG Compliance Toolkit",
    page_icon="🌱",
    layout="wide",
)

st.title("🌱 LeineTech GmbH — ESG & Sustainability Compliance Toolkit")
st.markdown(
    "**Case Study:** Fictional precision machinery manufacturer (Hannover region, Germany | ~320 employees | €68M turnover).  \n"
    "End-to-end Python workflow covering **GHG Protocol (Scope 1–3)**, **CSRD/ESRS Double Materiality**, **EU Taxonomy**, and **EcoVadis Readiness**."
)

tab1, tab2, tab3, tab4 = st.tabs([
    "🌍 Carbon Footprint (Scope 1–3)",
    "📊 Double Materiality (DMA)",
    "🏛️ EU Taxonomy",
    "🏅 EcoVadis Readiness",
])

with tab1:
    st.subheader("Corporate Carbon Footprint (Market-Based)")
    c1, c2, c3 = st.columns(3)
    c1.metric("Baseline Total (2025)", "4,732.5 tCO₂e")
    c2.metric("2030 Target Scenario", "3,113.5 tCO₂e", "-34.2%")
    c3.metric("Scope 3 Share", "73.9%", "Cat. 1 Steel/Aluminum dominant")

    col_img, col_tbl = st.columns([1.2, 1])
    with col_img:
        st.image(Image.open("outputs/charts/ccf_decarbonization_scenario.png"), use_container_width=True)
    with col_tbl:
        st.markdown("**Detailed Emissions Register**")
        ccf_df = pd.read_csv("data/leinetech_ccf_detailed.csv")
        st.dataframe(ccf_df, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Double Materiality Assessment (DMA) & ESRS Gap Analysis")
    dma_df = pd.read_csv("data/leinetech_dma_esrs.csv")
    mat_count = int(dma_df["Double_Materiality"].sum())
    st.metric("Material ESRS Topics (Threshold ≥ 3.0)", f"{mat_count} / {len(dma_df)}")

    col_img, col_tbl = st.columns([1.2, 1])
    with col_img:
        st.image(Image.open("outputs/charts/dma_matrix.png"), use_container_width=True)
    with col_tbl:
        st.markdown("**IRO Register & Data-Readiness Gaps**")
        st.dataframe(
            dma_df[["ESRS", "Topic", "Impact_Score", "Financial_Score", "Data_Status", "Key_Gap"]],
            use_container_width=True,
            hide_index=True,
        )

with tab3:
    st.subheader("EU Taxonomy Eligibility & Alignment Screening")
    kpi_df = pd.read_csv("data/leinetech_eu_taxonomy_kpis.csv")
    tax_df = pd.read_csv("data/leinetech_eu_taxonomy.csv")

    c1, c2, c3 = st.columns(3)
    for col, (_, row) in zip([c1, c2, c3], kpi_df.iterrows()):
        col.metric(f"{row['KPI']} Aligned", f"{row['Aligned_pct']}%", f"{row['Eligible_pct']}% Eligible")

    st.image(Image.open("outputs/charts/taxonomy_ecovadis_summary.png"), use_container_width=True)
    st.markdown("**Activity-Level Screening**")
    st.dataframe(tax_df, use_container_width=True, hide_index=True)

with tab4:
    st.subheader("EcoVadis Mock Scorecard & Corrective Action Plan")
    evo_df = pd.read_csv("data/leinetech_ecovadis_scorecard.csv")
    overall = (evo_df["Score"] * evo_df["Weight"]).sum()
    target = (evo_df["Target"] * evo_df["Weight"]).sum()

    c1, c2 = st.columns(2)
    c1.metric("Current Weighted Score", f"{overall:.1f} / 100")
    c2.metric("Target Weighted Score", f"{target:.1f} / 100", f"+{target - overall:.1f} pts")

    st.dataframe(evo_df, use_container_width=True, hide_index=True)
