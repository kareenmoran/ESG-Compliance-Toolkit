import os
import pandas as pd

os.makedirs("outputs", exist_ok=True)
out_path = "outputs/LeineTech_ESRS_Data_Collection_Template.xlsx"

audit_rows = [
    ["E1-01", "ESRS E1-6", "Scope 1 — Stationary Combustion (Natural Gas)", "Facilities", "kWh", "1,350,000", "Utility invoices (2025)", "5 — High (Primary)", "Verified"],
    ["E1-02", "ESRS E1-6", "Scope 1 — Mobile Combustion (Diesel/Petrol Fleet)", "Fleet / Ops", "L", "123,000", "Fuel card ERP export", "5 — High (Primary)", "Verified"],
    ["E1-03", "ESRS E1-6", "Scope 2 — Electricity (Location & Market-Based)", "Facilities", "kWh", "2,400,000", "Utility bills + GoO certificates", "5 — High (Primary)", "Verified"],
    ["E1-04", "ESRS E1-6", "Scope 3 Cat. 1 — Purchased Steel & Aluminum", "Procurement", "t", "1,450", "ERP spend + supplier EPDs (pending)", "2 — Low (Industry Avg.)", "Action Required"],
    ["E1-05", "ESRS E1-6", "Scope 3 Cat. 4 — Upstream Road Freight", "Logistics", "tkm", "850,000", "Carrier invoices / freight logs", "3 — Medium (UBA EF)", "In Progress"],
    ["E1-06", "ESRS E1-6", "Scope 3 Cat. 5 — Waste Generated in Operations", "EHS / Ops", "t", "180", "Waste contractor manifests", "4 — Good (DEFRA EF)", "Verified"],
    ["E1-07", "ESRS E1-6", "Scope 3 Cat. 7 — Employee Commuting", "HR", "pkm", "1,920,000", "Annual employee mobility survey", "3 — Medium (Survey)", "In Progress"],
    ["E5-01", "ESRS E5-4", "Recycled Content Input Share (Metals)", "Procurement", "%", "TBD", "Supplier material certificates", "2 — Low (Missing)", "Gap"],
    ["S1-01", "ESRS S1-14", "Total Recordable Incident Rate (TRIR) & OHS Hours", "HR / EHS", "Rate / hrs", "TBD", "EHS incident & training register", "3 — Medium (Manual)", "In Progress"],
    ["S2-01", "ESRS S2-4", "Supplier Code of Conduct Sign-off (% Spend)", "Procurement", "%", "TBD", "Signed CoC tracker (top 80% spend)", "1 — Gap (Not tracked)", "Action Required"],
    ["G1-01", "ESRS G1-3", "Anti-Bribery E-Learning Completion & Whistleblowing", "Legal / HR", "% / count", "TBD", "LMS report + ethics hotline log", "3 — Medium (Partial)", "In Progress"],
]

columns = [
    "Data_Point_ID", "ESRS_Reference", "Disclosure_Item", "Department_Owner",
    "Unit", "FY2025_Value", "Source_Evidence_Required", "Data_Quality_Rating", "Audit_Status"
]

df = pd.DataFrame(audit_rows, columns=columns)

with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="ESRS_Data_Register", index=False)
    ws = writer.sheets["ESRS_Data_Register"]
    for col_cells in ws.columns:
        max_len = max(len(str(c.value or "")) for c in col_cells)
        ws.column_dimensions[col_cells[0].column_letter].width = min(max_len + 4, 42)

print(f"Generated {out_path}")