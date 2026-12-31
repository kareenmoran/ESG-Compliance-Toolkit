# ESG & Sustainability Compliance Toolkit — LeineTech GmbH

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