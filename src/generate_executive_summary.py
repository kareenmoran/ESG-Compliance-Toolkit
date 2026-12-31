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

cell_style = ParagraphStyle(
    "CellCustom", parent=styles["Normal"], fontSize=8, leading=10.5, textColor=dark
)
cell_center = ParagraphStyle(
    "CellCenter", parent=cell_style, alignment=1
)
header_style = ParagraphStyle(
    "HeaderCustom", parent=styles["Normal"], fontSize=8.2, leading=10, textColor=colors.white, fontName="Helvetica-Bold"
)
header_center = ParagraphStyle(
    "HeaderCenter", parent=header_style, alignment=1
)

action_data = [
    [
        Paragraph("#", header_center),
        Paragraph("Action Item", header_style),
        Paragraph("Framework Link", header_style),
        Paragraph("Owner", header_style),
        Paragraph("Timeline", header_center),
        Paragraph("Impact", header_center),
    ],
    [
        Paragraph("1", cell_center),
        Paragraph("Roll out Supplier Code of Conduct to top 80% spend &amp; initiate audit tracking", cell_style),
        Paragraph("EcoVadis (Proc.)<br/>ESRS S2", cell_style),
        Paragraph("Procurement", cell_style),
        Paragraph("Q1–Q2", cell_center),
        Paragraph("High", cell_center),
    ],
    [
        Paragraph("2", cell_center),
        Paragraph("Transition remaining grid power to 100% certified renewable tariff (GoOs)", cell_style),
        Paragraph("GHG Scope 2<br/>ESRS E1", cell_style),
        Paragraph("Facilities", cell_style),
        Paragraph("Q1–Q2", cell_center),
        Paragraph("High", cell_center),
    ],
    [
        Paragraph("3", cell_center),
        Paragraph("Collect primary Cat. 1 emission factors from top 10 steel &amp; aluminum suppliers", cell_style),
        Paragraph("GHG Scope 3<br/>EcoVadis (Env.)", cell_style),
        Paragraph("Procurement &amp;<br/>Sustainability", cell_style),
        Paragraph("Q2–Q4", cell_center),
        Paragraph("High", cell_center),
    ],
    [
        Paragraph("4", cell_center),
        Paragraph("Compile DNSH evidence for Industrial Recycling &amp; Scrap Recovery (NACE E38.3)", cell_style),
        Paragraph("EU Taxonomy<br/>ESRS E5", cell_style),
        Paragraph("Operations &amp;<br/>EHS", cell_style),
        Paragraph("Q2–Q3", cell_center),
        Paragraph("Medium", cell_center),
    ],
    [
        Paragraph("5", cell_center),
        Paragraph("Standardize TRIR, OHS training hours, and anti-bribery e-learning KPIs", cell_style),
        Paragraph("ESRS S1 / G1<br/>EcoVadis (Ethics)", cell_style),
        Paragraph("HR &amp; Legal", cell_style),
        Paragraph("Q1–Q3", cell_center),
        Paragraph("Medium", cell_center),
    ],
]

action_tbl = Table(action_data, colWidths=[8*mm, 72*mm, 30*mm, 28*mm, 19*mm, 19*mm], repeatRows=1)
action_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), dark),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, light_bg]),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cbd5e1")),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
elements.append(action_tbl)