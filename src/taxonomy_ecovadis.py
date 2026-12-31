import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("data", exist_ok=True)
os.makedirs("outputs/charts", exist_ok=True)

# 1. EU Taxonomy Screening (Turnover = €68M, CapEx = €4.2M, OpEx = €1.8M)
taxonomy_data = [
    {"Activity": "Precision Metal Components (Conventional)", "NACE": "C25.6", "Eligible": False, "Aligned": False, "Turnover_EUR_M": 44.2, "CapEx_EUR_M": 1.1, "OpEx_EUR_M": 0.9, "Notes": "Non-eligible core manufacturing"},
    {"Activity": "Low-Carbon Machinery Retrofit Kits", "NACE": "C28.9", "Eligible": True, "Aligned": True, "Turnover_EUR_M": 16.3, "CapEx_EUR_M": 1.4, "OpEx_EUR_M": 0.4, "Notes": "Substantial contribution to CCM + DNSH met"},
    {"Activity": "Industrial Recycling & Scrap Recovery", "NACE": "E38.3", "Eligible": True, "Aligned": False, "Turnover_EUR_M": 7.5, "CapEx_EUR_M": 0.6, "OpEx_EUR_M": 0.2, "Notes": "Eligible; DNSH documentation pending"},
    {"Activity": "Rooftop Solar PV & Heat Pump Installation", "NACE": "D35.1", "Eligible": True, "Aligned": True, "Turnover_EUR_M": 0.0, "CapEx_EUR_M": 1.1, "OpEx_EUR_M": 0.3, "Notes": "Aligned CapEx/OpEx enabling decarbonization"},
]

tax_df = pd.DataFrame(taxonomy_data)
tax_df.to_csv("data/leinetech_eu_taxonomy.csv", index=False)

kpis = []
for metric in ["Turnover_EUR_M", "CapEx_EUR_M", "OpEx_EUR_M"]:
    total = tax_df[metric].sum()
    elig = tax_df.loc[tax_df["Eligible"], metric].sum()
    align = tax_df.loc[tax_df["Aligned"], metric].sum()
    kpis.append({
        "KPI": metric.replace("_EUR_M", ""),
        "Total_EUR_M": round(total, 1),
        "Eligible_pct": round(elig / total * 100, 1),
        "Aligned_pct": round(align / total * 100, 1),
    })
kpi_df = pd.DataFrame(kpis)
kpi_df.to_csv("data/leinetech_eu_taxonomy_kpis.csv", index=False)

# 2. EcoVadis Mock Scorecard (0-100 scale)
ecovadis_data = [
    {"Pillar": "Environment", "Weight": 0.40, "Score": 68, "Target": 78, "Priority_Action": "Publish primary Scope 3 Cat. 1 supplier emission factors"},
    {"Pillar": "Labor & Human Rights", "Weight": 0.30, "Score": 62, "Target": 72, "Priority_Action": "Standardize TRIR & OHS training hours tracking"},
    {"Pillar": "Ethics", "Weight": 0.15, "Score": 58, "Target": 70, "Priority_Action": "Formalize anti-bribery e-learning & whistleblowing KPI"},
    {"Pillar": "Sustainable Procurement", "Weight": 0.15, "Score": 45, "Target": 65, "Priority_Action": "Roll out Supplier Code of Conduct to top 80% spend"},
]

evo_df = pd.DataFrame(ecovadis_data)
evo_df.to_csv("data/leinetech_ecovadis_scorecard.csv", index=False)

overall_score = (evo_df["Score"] * evo_df["Weight"]).sum()
overall_target = (evo_df["Target"] * evo_df["Weight"]).sum()

# Plot: 2-Panel Summary (EU Taxonomy KPIs + EcoVadis Pillars)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8), dpi=150)

# Left panel: EU Taxonomy
x = range(len(kpi_df))
width = 0.35
ax1.bar([i - width/2 for i in x], kpi_df["Eligible_pct"], width, label="Eligible (%)", color="#93c5fd")
ax1.bar([i + width/2 for i in x], kpi_df["Aligned_pct"], width, label="Aligned (%)", color="#1d4ed8")
ax1.set_xticks(list(x))
ax1.set_xticklabels(kpi_df["KPI"], fontweight="bold")
ax1.set_ylim(0, 100)
ax1.set_ylabel("Share of Total (%)")
ax1.set_title("EU Taxonomy KPIs (LeineTech GmbH)", fontsize=11, fontweight="bold")
ax1.grid(axis="y", linestyle="--", alpha=0.4)
ax1.legend(frameon=False)

for i, row in kpi_df.iterrows():
    ax1.text(i - width/2, row["Eligible_pct"] + 2, f"{row['Eligible_pct']}%", ha="center", fontsize=8, fontweight="bold")
    ax1.text(i + width/2, row["Aligned_pct"] + 2, f"{row['Aligned_pct']}%", ha="center", fontsize=8, fontweight="bold")

# Right panel: EcoVadis
y = range(len(evo_df))
ax2.barh([i + 0.18 for i in y], evo_df["Score"], height=0.35, label="Current Score", color="#0f766e")
ax2.barh([i - 0.18 for i in y], evo_df["Target"], height=0.35, label="Target Score", color="#99f6e4")
ax2.set_yticks(list(y))
ax2.set_yticklabels(evo_df["Pillar"], fontsize=9, fontweight="bold")
ax2.invert_yaxis()
ax2.set_xlim(0, 100)
ax2.set_xlabel("Score (0–100)")
ax2.set_title(f"EcoVadis Readiness ({overall_score:.1f} → {overall_target:.1f})", fontsize=11, fontweight="bold")
ax2.grid(axis="x", linestyle="--", alpha=0.4)
ax2.legend(frameon=False, loc="lower right")

for i, row in evo_df.iterrows():
    ax2.text(row["Score"] + 1.5, i + 0.22, f"{row['Score']}", va="center", fontsize=8, fontweight="bold")
    ax2.text(row["Target"] + 1.5, i - 0.14, f"{row['Target']}", va="center", fontsize=8, color="#0f766e")

plt.tight_layout()
plt.savefig("outputs/charts/taxonomy_ecovadis_summary.png", dpi=150)
plt.close()

print("=== LeineTech GmbH — EU Taxonomy KPIs ===")
print(kpi_df.to_string(index=False))
print("\n=== LeineTech GmbH — EcoVadis Mock Scorecard ===")
print(evo_df[["Pillar", "Weight", "Score", "Target"]].to_string(index=False))
print(f"\nWeighted EcoVadis Score: {overall_score:.1f}/100 (Target: {overall_target:.1f}/100)")
print("Saved CSVs to data/ and chart to outputs/charts/taxonomy_ecovadis_summary.png")
