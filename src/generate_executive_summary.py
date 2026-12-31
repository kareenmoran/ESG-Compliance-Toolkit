import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.enums import TA_JUSTIFY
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
    rightMargin=15 * mm,
    leftMargin=15 * mm,
    topMargin=14 * mm,
    bottomMargin=14 * mm,
)

styles = getSampleStyleSheet()
primary = colors.HexColor("#1d4ed8")
dark = colors.HexColor("#0f172a")
slate = colors.HexColor("#475569")
light_bg = colors.HexColor("#f1f5f9")
border = colors.HexColor("#cbd5e1")

title_style = ParagraphStyle("TitleCustom", parent=styles["Title"], fontSize=18, leading=22, textColor=dark, spaceAfter=4, alignment=0)
subtitle_style = ParagraphStyle("SubCustom", parent=styles["Normal"], fontSize=9, leading=12, textColor=slate, spaceAfter=10)
h2_style = ParagraphStyle("H2Custom", parent=styles["Heading2"], fontSize=12, leading=15, textColor=primary, spaceBefore=10, spaceAfter=5)
body_style = ParagraphStyle(
    "BodyCustom",
    parent=styles["Normal"],
    fontSize=9,
    leading=13,
    textColor=dark,
    alignment=TA_JUSTIFY,
)
small_style = ParagraphStyle("SmallCustom", parent=styles["Normal"], fontSize=7.5, leading=10, textColor=slate)

kpi_val_style = ParagraphStyle("KpiVal", parent=styles["Normal"], fontSize=11, leading=13, fontName="Helvetica-Bold", textColor=primary, alignment=1)
kpi_lbl_style = ParagraphStyle("KpiLbl", parent=styles["Normal"], fontSize=7.2, leading=9.5, textColor=slate, alignment=1)

cell_style = ParagraphStyle("CellCustom", parent=styles["Normal"], fontSize=8, leading=10.5, textColor=dark)
cell_center = ParagraphStyle("CellCenter", parent=cell_style, alignment=1)
header_style = ParagraphStyle("HeaderCustom", parent=styles["Normal"], fontSize=8.2, leading=10, textColor=colors.white, fontName="Helvetica-Bold")
header_center = ParagraphStyle("HeaderCenter", parent=header_style, alignment=1)

elements = []

# --- PAGE 1: EXECUTIVE SNAPSHOT ---
elements.append(Paragraph("LeineTech GmbH &mdash; Executive Sustainability Summary", title_style))
elements.append(Paragraph(
    "Board Briefing | Reporting Basis: FY 2025 Baseline | Precision Machinery Manufacturing "
    "(Hannover Region, ~320 FTE, &euro;68.0M Turnover)",
    subtitle_style
))

kpi_data = [
    [
        Paragraph("4,732.5 tCO<sub>2</sub>e", kpi_val_style),
        Paragraph("-34.2% (2030)", kpi_val_style),
        Paragraph("7 / 9 ESRS", kpi_val_style),
        Paragraph("24.0% Aligned", kpi_val_style),
        Paragraph("61.2 &rarr; 73.0", kpi_val_style),
    ],
    [
        Paragraph("Scope 1&ndash;3 Baseline<br/>(73.9% Scope 3)", kpi_lbl_style),
        Paragraph("Target: 3,113.5 tCO<sub>2</sub>e<br/>(Market-Based)", kpi_lbl_style),
        Paragraph("Material Topics<br/>(DMA Threshold &ge; 3.0)", kpi_lbl_style),
        Paragraph("EU Taxonomy<br/>Turnover (59.5% CapEx)", kpi_lbl_style),
        Paragraph("EcoVadis Score<br/>(+11.8 pt Target)", kpi_lbl_style),
    ],
]
kpi_table = Table(kpi_data, colWidths=[36 * mm] * 5)
kpi_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), light_bg),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, 0), 8),
    ("BOTTOMPADDING", (0, 0), (-1, 0), 2),
    ("TOPPADDING", (0, 1), (-1, 1), 2),
    ("BOTTOMPADDING", (0, 1), (-1, 1), 8),
    ("BOX", (0, 0), (-1, -1), 0.6, border),
    ("INNERGRID", (0, 0), (-1, -1), 0.4, border),
]))
elements.append(kpi_table)
elements.append(Spacer(1, 10))

elements.append(Paragraph("1. Strategic Key Findings", h2_style))
elements.append(Paragraph(
    "&bull; <b>Emissions Hotspot:</b> Purchased goods and services (Scope 3 Cat. 1 &mdash; steel &amp; aluminum) "
    "represent the dominant share of LeineTech's 4,732.5 tCO<sub>2</sub>e baseline. Achieving the -34.2% 2030 target "
    "requires shifting to 100% renewable electricity, 50% fleet electrification, and 30% lower-carbon recycled metals.<br/>"
    "&bull; <b>CSRD / ESRS Readiness:</b> 7 of 9 evaluated ESRS topics meet the double materiality threshold (&ge; 3.0). "
    "Climate Mitigation (E1), Circular Economy (E5), and Own Workforce (S1) carry the highest combined impact and financial scores.<br/>"
    "&bull; <b>EU Taxonomy Position:</b> While conventional machining remains non-eligible, Low-Carbon Machinery Retrofit Kits "
    "and decarbonization CapEx already drive <b>59.5% aligned CapEx</b> and <b>24.0% aligned Turnover</b>.<br/>"
    "&bull; <b>EcoVadis Gap:</b> At <b>61.2 / 100</b>, the company's single largest score lever is "
    "<i>Sustainable Procurement (45 / 100)</i>.",
    body_style
))
elements.append(Spacer(1, 10))

if os.path.exists("outputs/charts/ccf_decarbonization_scenario.png") and os.path.exists("outputs/charts/dma_matrix.png"):
    img1 = Image("outputs/charts/ccf_decarbonization_scenario.png", width=88 * mm, height=58 * mm)
    img2 = Image("outputs/charts/dma_matrix.png", width=88 * mm, height=58 * mm)
    chart_tbl = Table([[img1, img2]], colWidths=[90 * mm, 90 * mm])
    chart_tbl.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    elements.append(chart_tbl)
    elements.append(Spacer(1, 6))
elements.append(Paragraph(
    "<b>Corporate Carbon Footprint (left):</b> Total market-based emissions drop by <b>34.2%</b> from "
    "<b>4,732.5 tCO<sub>2</sub>e</b> (FY 2025 baseline) to <b>3,113.5 tCO<sub>2</sub>e</b> by 2030. "
    "Scope 3 purchased goods and services dominate both scenarios, underscoring that supplier engagement and "
    "recycled-metal sourcing are essential alongside 100% renewable power and fleet electrification.<br/>"
    "<b>Double Materiality Matrix (right):</b> Seven of nine evaluated ESRS topics exceed the &ge; 3.0 materiality "
    "threshold (shaded blue quadrant). <i>E1 Climate Change Mitigation</i>, <i>S1 Own Workforce</i>, and "
    "<i>E5 Circular Economy</i> score highest on both impact and financial materiality, while "
    "<i>E3 Water &amp; Marine Resources</i> and <i>E4 Biodiversity</i> currently fall below the reporting threshold.",
    body_style
))

elements.append(Spacer(1, 8))
elements.append(Paragraph(
    "Note: Synthetic portfolio case study built with Python (GHG Protocol, CSRD/ESRS, EU Taxonomy, EcoVadis).",
    small_style
))

elements.append(PageBreak())

# --- PAGE 2: 12-MONTH PRIORITIZED ACTION PLAN ---
elements.append(Paragraph("2. Prioritized 12-Month Action Plan", h2_style))
elements.append(Paragraph(
    "To close audit gaps before formal CSRD reporting and lift the EcoVadis score from <b>61.2 to 73.0</b>, "
    "management should execute five prioritized workstreams over the next four quarters:",
    body_style
))
elements.append(Spacer(1, 8))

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
        Paragraph("Q1&ndash;Q2", cell_center),
        Paragraph("High", cell_center),
    ],
    [
        Paragraph("2", cell_center),
        Paragraph("Transition remaining grid power to 100% certified renewable tariff (GoOs)", cell_style),
        Paragraph("GHG Scope 2<br/>ESRS E1", cell_style),
        Paragraph("Facilities", cell_style),
        Paragraph("Q1&ndash;Q2", cell_center),
        Paragraph("High", cell_center),
    ],
    [
        Paragraph("3", cell_center),
        Paragraph("Collect primary Cat. 1 emission factors from top 10 steel &amp; aluminum suppliers", cell_style),
        Paragraph("GHG Scope 3<br/>EcoVadis (Env.)", cell_style),
        Paragraph("Procurement &amp;<br/>Sustainability", cell_style),
        Paragraph("Q2&ndash;Q4", cell_center),
        Paragraph("High", cell_center),
    ],
    [
        Paragraph("4", cell_center),
        Paragraph("Compile DNSH evidence for Industrial Recycling &amp; Scrap Recovery (NACE E38.3)", cell_style),
        Paragraph("EU Taxonomy<br/>ESRS E5", cell_style),
        Paragraph("Operations &amp;<br/>EHS", cell_style),
        Paragraph("Q2&ndash;Q3", cell_center),
        Paragraph("Medium", cell_center),
    ],
    [
        Paragraph("5", cell_center),
        Paragraph("Standardize TRIR, OHS training hours, and anti-bribery e-learning KPIs", cell_style),
        Paragraph("ESRS S1 / G1<br/>EcoVadis (Ethics)", cell_style),
        Paragraph("HR &amp; Legal", cell_style),
        Paragraph("Q1&ndash;Q3", cell_center),
        Paragraph("Medium", cell_center),
    ],
]

action_tbl = Table(action_data, colWidths=[8 * mm, 74 * mm, 31 * mm, 29 * mm, 19 * mm, 19 * mm], repeatRows=1)
action_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), dark),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, light_bg]),
    ("GRID", (0, 0), (-1, -1), 0.4, border),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
elements.append(action_tbl)
elements.append(Spacer(1, 10))
elements.append(Spacer(1, 6))
elements.append(Paragraph(
    "<b>Execution Focus:</b> Workstreams 1&ndash;3 carry <b>High</b> impact ratings and directly target the largest "
    "score and emissions levers&mdash;closing the Sustainable Procurement gap (EcoVadis), eliminating Scope 2 "
    "market-based electricity emissions via GoOs, and replacing industry-average Scope 3 Cat. 1 factors with primary "
    "supplier EPDs. Workstreams 4&ndash;5 strengthen audit readiness by compiling DNSH evidence and standardizing "
    "HR, safety, and ethics KPIs across departments.",
    body_style
))

elements.append(Paragraph("3. EU Taxonomy &amp; EcoVadis Visual Summary", h2_style))
if os.path.exists("outputs/charts/taxonomy_ecovadis_summary.png"):
    elements.append(Image("outputs/charts/taxonomy_ecovadis_summary.png", width=178 * mm, height=76 * mm))
    elements.append(Spacer(1, 5))

elements.append(Paragraph(
    "<b>EU Taxonomy KPIs (left):</b> Decarbonization investments drive the strongest alignment in <b>CapEx</b> "
    "(73.8% eligible; 59.5% aligned), followed by <b>OpEx</b> (50.0% eligible; 38.9% aligned) and <b>Turnover</b> "
    "(35.0% eligible; 24.0% aligned). Closing the gap between eligible and aligned shares depends primarily on "
    "completing <i>Do No Significant Harm (DNSH)</i> evidence for recycling and retrofit activities.<br/>"
    "<b>EcoVadis Readiness (right):</b> The weighted score rises from <b>61.2 to 73.0 / 100</b> (+11.8 points) "
    "across all four pillars&mdash;Environment (68 &rarr; 78), Labor &amp; Human Rights (62 &rarr; 72), "
    "Ethics (58 &rarr; 70), and Sustainable Procurement (45 &rarr; 65). Addressing the +20-point jump in "
    "Sustainable Procurement is the single largest lever for overall rating improvement.",
    body_style
))
doc.build(elements)