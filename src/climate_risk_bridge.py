import pandas as pd
from pathlib import Path

OUT_DIR = Path("outputs")
OUT_DIR.mkdir(exist_ok=True)

# LeineTech GmbH representative sites in Region Hannover
records = [
    {
        "Site": "Hannover-List (Main Plant)",
        "Coordinates": "52.3935, 9.7540",
        "EU_Taxonomy_Appendix_A_Hazard": "Heat Stress (Chronic — Temperature)",
        "Companion_Model_Source": "Region Hannover Urban Heat Risk (Landsat 9 STAC / H3)",
        "Baseline_Risk_Tier": "High",
        "Key_Indicator": "SUHI +12.4 °C peak region; urban LST anomaly",
        "Adaptation_DNSH_Measure": "Cool-roof coating, HVAC heat-recovery upgrade, green façade shading",
        "Framework_Link": "ESRS E1-9 / EU Taxonomy App. A",
    },
    {
        "Site": "Hannover-List (Main Plant)",
        "Coordinates": "52.3935, 9.7540",
        "EU_Taxonomy_Appendix_A_Hazard": "Fluvial Flooding (Acute — Water)",
        "Companion_Model_Source": "Region Hannover Flood Risk (Copernicus DEM / OSM)",
        "Baseline_Risk_Tier": "Low–Moderate",
        "Key_Indicator": "Elevation & distance to waterways (UTM 32N index)",
        "Adaptation_DNSH_Measure": "Permeable yard paving, backflow valves, annual emergency drill",
        "Framework_Link": "ESRS E1-9 / EU Taxonomy App. A",
    },
    {
        "Site": "Langenhagen (Scrap & Logistics Hub)",
        "Coordinates": "52.4450, 9.7400",
        "EU_Taxonomy_Appendix_A_Hazard": "Heat Stress (Chronic — Temperature)",
        "Companion_Model_Source": "Region Hannover Urban Heat Risk (Landsat 9 STAC / H3)",
        "Baseline_Risk_Tier": "Moderate",
        "Key_Indicator": "Moderate impervious surface ratio; peripheral urban heat",
        "Adaptation_DNSH_Measure": "Shaded loading bays, shift scheduling adjustments during heatwaves",
        "Framework_Link": "ESRS E1-9 / EU Taxonomy App. A",
    },
    {
        "Site": "Langenhagen (Scrap & Logistics Hub)",
        "Coordinates": "52.4450, 9.7400",
        "EU_Taxonomy_Appendix_A_Hazard": "Heavy Precipitation / Surface Runoff (Acute — Water)",
        "Companion_Model_Source": "Region Hannover Flood Risk (Copernicus DEM / OSM)",
        "Baseline_Risk_Tier": "Moderate",
        "Key_Indicator": "Low local terrain slope; stormwater drainage sensitivity",
        "Adaptation_DNSH_Measure": "Retention swale & oil-water separator inspection (DNSH)",
        "Framework_Link": "ESRS E1-9 / EU Taxonomy App. A",
    },
]

df = pd.DataFrame(records)
csv_path = OUT_DIR / "LeineTech_EU_Taxonomy_AppendixA_Climate_Risk.csv"
df.to_csv(csv_path, index=False)
print(f"Saved: {csv_path}")
print(df[["Site", "EU_Taxonomy_Appendix_A_Hazard", "Baseline_Risk_Tier"]].to_string(index=False))