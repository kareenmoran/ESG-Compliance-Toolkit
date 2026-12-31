import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("data", exist_ok=True)
os.makedirs("outputs/charts", exist_ok=True)

# Double Materiality Assessment (DMA) register for LeineTech GmbH
# Scores on a 1 (Low) to 5 (Critical) scale; threshold >= 3.0 = Material
iro_data = [
    {"ESRS": "E1", "Topic": "Climate Change Mitigation (Scope 1-3)", "Impact_Score": 4.6, "Financial_Score": 4.3, "Data_Status": "Ready (CCF complete)", "Key_Gap": "Collect primary supplier EF for Cat. 1"},
    {"ESRS": "E1", "Topic": "Climate Change Adaptation (Flood/Heat)", "Impact_Score": 3.4, "Financial_Score": 3.8, "Data_Status": "Partial", "Key_Gap": "Site-level climate risk assessment needed"},
    {"ESRS": "E2", "Topic": "Pollution (Air, Water, Substances)", "Impact_Score": 3.5, "Financial_Score": 2.8, "Data_Status": "Partial", "Key_Gap": "Consolidate VOC/wastewater monitoring logs"},
    {"ESRS": "E3", "Topic": "Water & Marine Resources", "Impact_Score": 2.6, "Financial_Score": 2.2, "Data_Status": "Low priority", "Key_Gap": "Verify municipal water withdrawal data"},
    {"ESRS": "E4", "Topic": "Biodiversity & Ecosystems", "Impact_Score": 2.1, "Financial_Score": 1.8, "Data_Status": "Low priority", "Key_Gap": "Document site proximity to protected areas"},
    {"ESRS": "E5", "Topic": "Circular Economy (Metal Scrap & Waste)", "Impact_Score": 4.1, "Financial_Score": 3.7, "Data_Status": "Partial", "Key_Gap": "Quantify % recycled input steel/aluminum"},
    {"ESRS": "S1", "Topic": "Own Workforce (Health & Safety)", "Impact_Score": 4.2, "Financial_Score": 3.5, "Data_Status": "Partial", "Key_Gap": "Standardize TRIR & training hours reporting"},
    {"ESRS": "S2", "Topic": "Workers in the Value Chain", "Impact_Score": 3.2, "Financial_Score": 3.1, "Data_Status": "Gap", "Key_Gap": "Implement supplier Code of Conduct audits"},
    {"ESRS": "G1", "Topic": "Business Conduct (Ethics & Anti-Bribery)", "Impact_Score": 3.1, "Financial_Score": 3.4, "Data_Status": "Partial", "Key_Gap": "Formalize whistleblowing & ethics training KPIs"},
]

df = pd.DataFrame(iro_data)
df["Material_Impact"] = df["Impact_Score"] >= 3.0
df["Material_Financial"] = df["Financial_Score"] >= 3.0
df["Double_Materiality"] = df["Material_Impact"] | df["Material_Financial"]

df.to_csv("data/leinetech_dma_esrs.csv", index=False)

# Plot: Double Materiality Matrix
fig, ax = plt.subplots(figsize=(8.5, 6), dpi=150)

# Threshold lines
ax.axhline(3.0, color="#888888", linestyle="--", linewidth=1)
ax.axvline(3.0, color="#888888", linestyle="--", linewidth=1)

# Shaded Materiality Quadrant
ax.fill_between([3.0, 5.2], 3.0, 5.2, color="#e6f2ff", alpha=0.6, zorder=0)

colors = df["Double_Materiality"].map({True: "#1d4ed8", False: "#9ca3af"})
ax.scatter(df["Financial_Score"], df["Impact_Score"], c=colors, s=160, edgecolors="white", linewidth=1.5, zorder=3)

# Labels
for _, row in df.iterrows():
    offset_y = 0.12
    ax.text(
        row["Financial_Score"], row["Impact_Score"] + offset_y,
        f"{row['ESRS']}: {row['Topic'].split('(')[0].strip()}",
        fontsize=8, ha="center", va="bottom", fontweight="bold" if row["Double_Materiality"] else "normal"
    )

ax.set_xlim(1.3, 5.1)
ax.set_ylim(1.5, 5.2)
ax.set_xlabel("Financial Materiality (Risks & Opportunities to LeineTech)", fontsize=10, fontweight="bold")
ax.set_ylabel("Impact Materiality (People & Environment)", fontsize=10, fontweight="bold")
ax.set_title("LeineTech GmbH — Double Materiality Assessment (DMA) Matrix\nESRS Threshold ≥ 3.0 (Blue = Material Topic)", fontsize=12, fontweight="bold")
ax.grid(True, linestyle=":", alpha=0.4)

plt.tight_layout()
plt.savefig("outputs/charts/dma_matrix.png", dpi=150)
plt.close()

print("=== LeineTech GmbH — DMA & ESRS Gap Analysis ===")
print(df[["ESRS", "Impact_Score", "Financial_Score", "Double_Materiality", "Data_Status"]].to_string(index=False))
print(f"\nMaterial ESRS Topics: {df['Double_Materiality'].sum()} of {len(df)}")
print("Saved CSV to data/leinetech_dma_esrs.csv and chart to outputs/charts/dma_matrix.png")
