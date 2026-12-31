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

## Additional Compliance & Geospatial Modules
- **Physical Climate Risk Screening (EU Taxonomy Appendix A / ESRS E1-9):** Site-level hazard matrix for two LeineTech GmbH facilities in Region Hannover (`outputs/LeineTech_EU_Taxonomy_AppendixA_Climate_Risk.csv`), bridging corporate sustainability disclosures with companion geospatial repositories (`Hannover-Flood-Risk` and `Hannover-Urban-Heat-Risk`).
- **LkSG / CSDDD Supply Chain Risk Screening:** Weighted supplier risk scoring across country risk (40%), sector risk (40%), and governance gaps (20%) with recommended Corrective Action Plans (`outputs/LeineTech_LkSG_Supplier_Risk_Screening.csv`).

## Audit Readiness & Data Quality Roadmap
- **Data Quality Ratings (DQR 1–5):** Scope 3 Cat. 1 (*steel & aluminum*) currently uses spend-based / industry-average factors (`DQR 2/5`). The next maturity step is replacing these with supplier-specific EPDs/PCRs and metered primary data (`DQR 4–5/5`).
- **EU Taxonomy DNSH Bottleneck:** Eligibility (`73.8%` CapEx / `35.0%` Turnover) currently exceeds alignment (`59.5%` / `24.0%`) due to missing *Do No Significant Harm (DNSH)* evidence—not core activity eligibility.
- **Dual Scope 2 Reporting:** Location-based and market-based electricity emissions are tracked separately per GHG Protocol Scope 2 Guidance to reflect both grid reality and contractual renewable tariffs (GoOs).


