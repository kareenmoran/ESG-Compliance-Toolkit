import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("data", exist_ok=True)
os.makedirs("outputs/charts", exist_ok=True)

# Synthetic activity data for LeineTech GmbH (Hannover region, ~320 employees, €68M turnover)
# Emission factors are representative German/EU benchmarks (kg CO2e per unit)
records = [
    # Scope 1: Direct emissions
    {"Scope": "Scope 1", "Category": "Stationary Combustion (Natural Gas)", "Unit": "kWh", "Activity": 1_850_000, "EF_kgCO2e": 0.201, "Source": "UBA benchmark"},
    {"Scope": "Scope 1", "Category": "Mobile Combustion (Diesel Fleet)", "Unit": "L", "Activity": 95_000, "EF_kgCO2e": 2.65, "Source": "UBA/DEFRA benchmark"},
    {"Scope": "Scope 1", "Category": "Mobile Combustion (Petrol Fleet)", "Unit": "L", "Activity": 28_000, "EF_kgCO2e": 2.32, "Source": "UBA/DEFRA benchmark"},

    # Scope 2: Indirect energy (Location-based vs. Market-based)
    {"Scope": "Scope 2 (Location-Based)", "Category": "Purchased Electricity (DE Grid Mix)", "Unit": "kWh", "Activity": 2_400_000, "EF_kgCO2e": 0.380, "Source": "UBA DE Grid Mix"},
    {"Scope": "Scope 2 (Market-Based)", "Category": "Purchased Electricity (40% Green Tariff)", "Unit": "kWh", "Activity": 2_400_000, "EF_kgCO2e": 0.228, "Source": "Supplier Mix"},

    # Scope 3: Value chain (key manufacturing categories)
    {"Scope": "Scope 3", "Category": "Cat. 1 - Purchased Goods (Steel/Aluminum)", "Unit": "t", "Activity": 1_450, "EF_kgCO2e": 2_100, "Source": "Industry Avg"},
    {"Scope": "Scope 3", "Category": "Cat. 4 - Upstream Transport (Road Freight)", "Unit": "tkm", "Activity": 850_000, "EF_kgCO2e": 0.115, "Source": "UBA Freight"},
    {"Scope": "Scope 3", "Category": "Cat. 5 - Waste Generated in Operations", "Unit": "t", "Activity": 180, "EF_kgCO2e": 420, "Source": "DEFRA Waste"},
    {"Scope": "Scope 3", "Category": "Cat. 7 - Employee Commuting", "Unit": "pkm", "Activity": 1_920_000, "EF_kgCO2e": 0.145, "Source": "UBA Commuting"},
]

df = pd.DataFrame(records)
df["tCO2e"] = (df["Activity"] * df["EF_kgCO2e"]) / 1_000.0
df.to_csv("data/leinetech_ccf_detailed.csv", index=False)

# Summary using Market-Based for Scope 2 total
df_mb = df[df["Scope"] != "Scope 2 (Location-Based)"].copy()
df_mb["Scope"] = df_mb["Scope"].replace("Scope 2 (Market-Based)", "Scope 2")
summary = df_mb.groupby("Scope", as_index=False)["tCO2e"].sum()
total_mb = summary["tCO2e"].sum()
summary["Share_pct"] = (summary["tCO2e"] / total_mb * 100).round(1)
summary.to_csv("data/leinetech_ccf_summary.csv", index=False)

# Simple Decarbonization Scenario (2030 Target)
s1_base = summary.loc[summary["Scope"] == "Scope 1", "tCO2e"].values[0]
s2_base = summary.loc[summary["Scope"] == "Scope 2", "tCO2e"].values[0]
s3_base = summary.loc[summary["Scope"] == "Scope 3", "tCO2e"].values[0]

fleet_tco2e = df[df["Category"].str.contains("Mobile")]["tCO2e"].sum()
cat1_tco2e = df[df["Category"].str.contains("Cat. 1")]["tCO2e"].values[0]

s1_2030 = s1_base - (0.5 * fleet_tco2e)
s2_2030 = 0.0
s3_2030 = s3_base - (0.3 * cat1_tco2e)

scenario_df = pd.DataFrame({
    "Scenario": ["Baseline (2025)", "Decarbonization (2030)"],
    "Scope 1": [s1_base, s1_2030],
    "Scope 2": [s2_base, s2_2030],
    "Scope 3": [s3_base, s3_2030],
})
scenario_df.to_csv("data/leinetech_decarb_scenario.csv", index=False)

# Plot: Stacked Bar Chart (Baseline vs 2030 Scenario)
fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
colors = ["#2c7fb8", "#7fcdbb", "#253494"]
scenario_df.set_index("Scenario")[["Scope 1", "Scope 2", "Scope 3"]].plot(
    kind="bar", stacked=True, color=colors, ax=ax, width=0.5
)
ax.set_title("LeineTech GmbH — Corporate Carbon Footprint (Market-Based)\nBaseline vs. 2030 Decarbonization Scenario", fontsize=12, fontweight="bold")
ax.set_ylabel("Emissions (tCO₂e)")
ax.set_xlabel("")
ax.tick_params(axis="x", rotation=0)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.legend(title="GHG Scope", frameon=False)

for idx, row in scenario_df.iterrows():
    tot = row["Scope 1"] + row["Scope 2"] + row["Scope 3"]
    ax.text(idx, tot + 120, f"{tot:,.0f} tCO₂e", ha="center", va="bottom", fontweight="bold", fontsize=10)

plt.tight_layout()
plt.savefig("outputs/charts/ccf_decarbonization_scenario.png", dpi=150)
plt.close()

print("=== LeineTech GmbH — CCF Summary (Market-Based) ===")
print(summary.to_string(index=False))
print(f"\nTotal Baseline (Market-Based): {total_mb:,.1f} tCO2e")
print(f"Total 2030 Scenario:           {s1_2030 + s2_2030 + s3_2030:,.1f} tCO2e")
reduction_pct = (1 - (s1_2030 + s2_2030 + s3_2030) / total_mb) * 100
print(f"Projected Reduction:           -{reduction_pct:.1f}%")
print("\nSaved CSVs to data/ and chart to outputs/charts/ccf_decarbonization_scenario.png")