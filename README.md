# ESG & Sustainability Compliance Toolkit — LeineTech GmbH
[![Live App](https://img.shields.io/badge/Streamlit-Live_Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://leinetech-esg-toolkit.streamlit.app/)
[![PDF Report](https://img.shields.io/badge/Executive_Summary-PDF-blue)](outputs/LeineTech_Executive_Sustainability_Summary.pdf)
[![Excel Template](https://img.shields.io/badge/ESRS_Audit_Register-Excel-217346?logo=microsoftexcel&logoColor=white)](outputs/LeineTech_ESRS_Data_Collection_Template.xlsx)

![Executive Summary Preview](docs/assets/executive_summary_preview.png)
![Streamlit Dashboard Preview](docs/assets/streamlit_dashboard.png)

End-to-end Python workflow and interactive **Streamlit** dashboard modeling corporate sustainability compliance for a fictional German *Mittelstand* precision machinery manufacturer (**LeineTech GmbH**, Hannover region | ~320 employees | €68M annual turnover).

Built to demonstrate practical, auditable data pipelines across **GHG Protocol (Scope 1–3)**, **CSRD/ESRS Double Materiality**, **EU Taxonomy**, and **EcoVadis Readiness**.

## Modules & Key Results
- **Corporate Carbon Footprint (Scope 1–3):** Baseline `4,732.5 tCO₂e` (`73.9%` Scope 3) → 2030 Scenario `3,113.5 tCO₂e` (**`-34.2%`**)
- **Double Materiality (DMA) & ESRS:** **7 of 9** ESRS topics flagged as material (`≥ 3.0` threshold)
- **EU Taxonomy KPIs:** Turnover `24.0%` Aligned | CapEx `59.5%` Aligned | OpEx `38.9%` Aligned
- **EcoVadis Mock Scorecard:** Weighted score `61.2 / 100` → Target `73.0 / 100`

## How to Run Locally
```bash
pip install pandas matplotlib streamlit pillow
python src/carbon_footprint.py
python src/dma_esrs.py
python src/taxonomy_ecovadis.py
streamlit run app/streamlit_app.py


## Executive Deliverables & Audit Trail
- **[Executive Sustainability Summary (PDF)](outputs/LeineTech_Executive_Sustainability_Summary.pdf):** 2-page board briefing summarizing FY 2025 baseline KPIs, visual findings, and a prioritized 12-month action plan.
- **[ESRS Data Collection Template (Excel)](outputs/LeineTech_ESRS_Data_Collection_Template.xlsx):** Audit-ready register linking ESRS disclosure points to department owners, source evidence requirements, and data-quality ratings (1–5).

## Methodological Assumptions & Lessons Learned
- **Scope 2 Dual Reporting:** Location-based and market-based electricity emissions are tracked separately in line with the GHG Protocol Scope 2 Guidance to reflect both grid reality and contractual renewable tariffs (GoOs).
- **Scope 3 Data Maturity:** Purchased goods and services (Cat. 1 — steel & aluminum) currently rely on industry-average emission factors (`Data Quality: 2/5`). Replacing these with primary supplier EPDs/PCRs is the highest-impact data-quality upgrade.
- **EU Taxonomy Bottleneck:** While *Industrial Recycling & Scrap Recovery* (`NACE E38.3`) is Taxonomy-eligible, alignment is currently gated by missing **Do No Significant Harm (DNSH)** documentation rather than core activity eligibility.
- **Physical Climate Risk Bridge:** Site-level climate risk screening (ESRS E1 Adaptation / EU Taxonomy Appendix A) directly connects to the companion geospatial projects for Region Hannover (`Hannover-Flood-Risk` and `Hannover-Urban-Heat-Risk`).


