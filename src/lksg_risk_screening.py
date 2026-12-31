import pandas as pd
from pathlib import Path

OUT_DIR = Path("outputs")
OUT_DIR.mkdir(exist_ok=True)

# Synthetic supplier dataset aligned with LeineTech GmbH (precision machinery)
suppliers = [
    {"Supplier": "StahlWerk Nord GmbH", "Category": "Specialty Steel", "Country": "Germany", "Spend_EUR": 4_200_000, "Country_Risk": 1.2, "Sector_Risk": 2.8, "Code_of_Conduct_Signed": True, "Audit_Status": "Verified"},
    {"Supplier": "AluTech Silesia Sp. z o.o.", "Category": "Aluminum Extrusions", "Country": "Poland", "Spend_EUR": 2_850_000, "Country_Risk": 1.8, "Sector_Risk": 3.4, "Code_of_Conduct_Signed": True, "Audit_Status": "Desktop Review"},
    {"Supplier": "Anadolu Metal Sanayi A.Ş.", "Category": "Castings & Forgings", "Country": "Turkey", "Spend_EUR": 1_900_000, "Country_Risk": 3.6, "Sector_Risk": 4.2, "Code_of_Conduct_Signed": True, "Audit_Status": "Pending"},
    {"Supplier": "Jiangsu Precision Parts Co.", "Category": "CNC Components", "Country": "China", "Spend_EUR": 2_400_000, "Country_Risk": 4.1, "Sector_Risk": 3.9, "Code_of_Conduct_Signed": False, "Audit_Status": "Not Started"},
    {"Supplier": "Gujarat Surface Coatings", "Category": "Electroplating / Chemicals", "Country": "India", "Spend_EUR": 980_000, "Country_Risk": 3.9, "Sector_Risk": 4.6, "Code_of_Conduct_Signed": False, "Audit_Status": "Not Started"},
    {"Supplier": "Sachsen Logistik AG", "Category": "Road Freight & Warehousing", "Country": "Germany", "Spend_EUR": 1_350_000, "Country_Risk": 1.2, "Sector_Risk": 2.2, "Code_of_Conduct_Signed": True, "Audit_Status": "Verified"},
    {"Supplier": "NordicGreen Power GmbH", "Category": "Industrial Electricity (GoO)", "Country": "Germany", "Spend_EUR": 760_000, "Country_Risk": 1.0, "Sector_Risk": 1.2, "Code_of_Conduct_Signed": True, "Audit_Status": "Verified"},
    {"Supplier": "Bohemia Tooling s.r.o.", "Category": "Carbide Cutting Tools", "Country": "Czechia", "Spend_EUR": 640_000, "Country_Risk": 1.6, "Sector_Risk": 2.5, "Code_of_Conduct_Signed": True, "Audit_Status": "Desktop Review"},
]

df = pd.DataFrame(suppliers)

# Governance gap score: 1.0 (Signed + Verified) to 5.0 (Unsigned + Not Started)
def gov_gap(row):
    score = 1.0 if row["Code_of_Conduct_Signed"] else 3.5
    if row["Audit_Status"] == "Pending":
        score += 1.0
    elif row["Audit_Status"] == "Not Started":
        score += 1.5
    elif row["Audit_Status"] == "Desktop Review":
        score += 0.5
    return min(score, 5.0)

df["Governance_Gap_Score"] = df.apply(gov_gap, axis=1)
df["Weighted_LkSG_Risk"] = (
    0.4 * df["Country_Risk"]
    + 0.4 * df["Sector_Risk"]
    + 0.2 * df["Governance_Gap_Score"]
).round(2)

def tier(score):
    if score >= 3.5:
        return "High (Priority Action)"
    elif score >= 2.2:
        return "Medium (Monitor)"
    return "Low"

def action(row):
    if row["Risk_Tier"].startswith("High"):
        return "Require Supplier CoC, request SAQ/EPD, schedule third-party audit"
    elif row["Risk_Tier"].startswith("Medium"):
        return "Annual self-assessment questionnaire & Scope 3 primary data request"
    return "Maintain annual compliance monitoring"

df["Risk_Tier"] = df["Weighted_LkSG_Risk"].apply(tier)
df["Recommended_CAP"] = df.apply(action, axis=1)

df = df.sort_values("Weighted_LkSG_Risk", ascending=False)
csv_path = OUT_DIR / "LeineTech_LkSG_Supplier_Risk_Screening.csv"
df.to_csv(csv_path, index=False)

print(f"Saved: {csv_path}")
print(df[["Supplier", "Country", "Weighted_LkSG_Risk", "Risk_Tier"]].to_string(index=False))