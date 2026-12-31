import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

os.makedirs("outputs", exist_ok=True)
out_path = "outputs/LeineTech_Executive_Sustainability_Summary.pdf"

doc = SimpleDocTemplate(
    out_path,
    pagesize=A4,
    rightMargin=16*mm, leftMargin=16*mm,
    topMargin=14*mm, bottomMargin=14*mm,
)

styles = getSampleStyleSheet()
primary = colors.HexColor("#1d4ed8")
dark = colors.HexColor("#0f172a")
slate = colors.HexColor("#475569")
light_bg = colors.HexColor("#f1f5f9")
accent = colors.HexColor("#0f766e")

title_style = ParagraphStyle("TitleCustom", parent=styles["Title"], fontSize=18, textColor=dark, spaceAfter=4, alignment=0)
subtitle_style = ParagraphStyle("SubCustom", parent=styles["Normal"], fontSize=9.5, textColor=slate, spaceAfter=10)
h2_style = ParagraphStyle("H2Custom", parent=styles["Heading2"], fontSize=12.5, textColor=primary, spaceBefore=10, spaceAfter=4)
body_style = ParagraphStyle("BodyCustom", parent=styles["Normal"], fontSize=9, leading=13, textColor=dark)
small_style = ParagraphStyle("SmallCustom", parent=styles["Normal"], fontSize=7.5, textColor=slate)

elements = []

# --- PAGE 1: EXECUTIVE SNAPSHOT ---
elements.append(Paragraph("LeineTech GmbH — Executive Sustainability Summary", title_style))
elements.append(Paragraph(
    "Board Briefing | Reporting Basis: FY 2025 Baseline | Precision Machinery Manufacturing (Hannover Region, ~320 FTE, €68.0M Turnover)",
    subtitle_style
))

# KPI Strip
kpi_data = [
    ["4,732.5 tCO₂e", "−34.2% (2030)", "7 / 9 ESRS", "24.0% Aligned", "61.2 → 73.0"],
    ["Scope 1–3 Baseline\n(73.9% Scope 3)", "Target: 3,113.5 tCO₂e\n(Market-Based)", "Material Topics\n(DMA Threshold ≥ 3.0)", "EU Taxonomy\nTurnover (59.5% CapEx)", "EcoVadis Score\n(+11.8 pt Target)"]
]
kpi_table = Table(kpi_data, colWidths=[35*mm]*5)
kpi_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), light_bg),
    ("BACKGROUND", (0, 1), (-1, 1), light_bg),
    ("TEXTCOLOR", (0, 0), (-1, 0), primary),
    ("TEXTCOLOR", (0, 1), (-1, 1), slate),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, 0), 11),
    ("FONTSIZE", (0, 1), (-1, 1), 7.2),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, 0), 8),
    ("BOTTOMPADDING", (0, 1), (-1, 1), 8),
    ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#cbd5e1")),
    ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cbd5e1")),
]))
elements.append(kpi_table)
elements.append(Spacer(1, 8))

elements.append(Paragraph("1. Strategic Key Findings", h2_style))
elements.append(Paragraph(
    "• <b>Emissions Hotspot:</b> Purchased goods and services (Scope 3 Cat. 1 — steel &amp; aluminum) represent the dominant share of LeineTech’s 4,732.5 tCO₂e baseline. Achieving the −34.2% 2030 target requires shifting to 100% renewable electricity, 50% fleet electrification, and 30% lower-carbon recycled metals.<br/>"
    "• <b>CSRD / ESRS Readiness:</b> 7 of 9 evaluated ESRS topics meet the double materiality threshold (≥ 3.0). Climate Mitigation (E1), Circular Economy (E5), and Own Workforce (S1) carry the highest combined impact and financial scores.<br/>"
    "• <b>EU Taxonomy Position:</b> While conventional machining remains non-eligible, Low-Carbon Machinery Retrofit Kits and decarbonization CapEx already drive <b>59.5% aligned CapEx</b> and <b>24.0% aligned Turnover</b>.<br/>"
    "• <b>EcoVadis Gap:</b> At <b>61.2 / 100</b>, the company’s single largest score lever is <i>Sustainable Procurement (45/100)</i>.",
    body_style
))
elements.append(Spacer(1, 8))

# Embed Charts Side by Side
if os.path.exists("outputs/charts/ccf_decarbonization_scenario.png") and os.path.exists("outputs/charts/dma_matrix.png"):
    img1 = Image("outputs/charts/ccf_decarbonization_scenario.png", width=86*mm, height=58*mm)
    img2 = Image("outputs/charts/dma_matrix.png", width=86*mm, height=58*mm)
    chart_tbl = Table([[img1, img2]], colWidths=[89*mm, 89*mm])
    chart_tbl.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    elements.append(chart_tbl)

elements.append(Spacer(1, 6))
elements.append(Paragraph("Note: Synthetic portfolio case study built with Python (GHG Protocol, CSRD/ESRS, EU Taxonomy, EcoVadis).", small_style))

elements.append(PageBreak())

# --- PAGE 2: 12-MONTH PRIORITIZED ACTION PLAN ---
elements.append(Paragraph("2. Prioritized 12-Month Action Plan", h2_style))
elements.append(Paragraph(
    "To close audit gaps before formal CSRD reporting and lift the EcoVadis score from <b>61.2 to 73.0</b>, management should execute five prioritized workstreams over the next four quarters:",
    body_style
))
elements.append(Spacer(1, 6))

action_data = [
    ["#", "Action Item", "Framework Link", "Owner", "Timeline", "Impact"],
    ["1", "Roll out Supplier Code of Conduct to top 80% spend & initiate audit tracking", "EcoVadis (Proc.)\nESRS S2", "Procurement", "Q1–Q2", "High"],
    ["2", "Transition remaining grid power to 100% certified renewable tariff (GoOs)", "GHG Scope 2\nESRS E1", "Facilities", "Q1–Q2", "High"],
    ["3", "Collect primary Cat. 1 emission factors from top 10 steel & aluminum suppliers", "GHG Scope 3\nEcoVadis (Env.)", "Procurement &\nSustainability", "Q2–Q4", "High"],
    ["4", "Compile DNSH evidence for Industrial Recycling & Scrap Recovery (NACE E38.3)", "EU Taxonomy\nESRS E5", "Operations &\nEHS", "Q2–Q3", "Medium"],
    ["5", "Standardize TRIR, OHS training hours, and anti-bribery e-learning KPIs", "ESRS S1 / G1\nEcoVadis (Ethics)", "HR & Legal", "Q1–Q3", "Medium"],
]

action_tbl = Table(action_data, colWidths=[8*mm, 68*mm, 29*mm, 26*mm, 22*mm, 22*mm])
action_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), dark),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 8.2),
    ("ALIGN", (0, 0), (0, -1), "CENTER"),
    ("ALIGN", (4, 0), (5, -1), "CENTER"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, light_bg]),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cbd5e1")),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
elements.append(action_tbl)
elements.append(Spacer(1, 10))

elements.append(Paragraph("3. EU Taxonomy & EcoVadis Visual Summary", h2_style))
if os.path.exists("outputs/charts/taxonomy_ecovadis_summary.png"):
    elements.append(Image("outputs/charts/taxonomy_ecovadis_summary.png", width=174*mm, height=76*mm))

elements.append(Spacer(1, 10))
elements.append(Paragraph("4. Data Quality & Next Governance Steps", h2_style))
elements.append(Paragraph(
    "• Maintain dual Scope 2 reporting (location-based and market-based) in accordance with the GHG Protocol Scope 2 Guidance.<br/>"
    "• Replace industry-average emission factors in Scope 3 Cat. 1 with primary supplier-specific data (PCR / EPD) on an annual cycle.<br/>"
    "• Pair quantitative disclosures with auditable source documentation (utility bills, ERP spend exports, EHS incident logs) using the accompanying <i>ESRS Data Collection Template</i>.",
    body_style
))

doc.build(elements)
print(f"Generated {out_path}")