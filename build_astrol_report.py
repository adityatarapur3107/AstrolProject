"""
build_astrol_report.py
-----------------------------------------------------------------
Generates a polished, professional PDF report for the "Astrol"
astrology project, using ONLY the data already produced by the
original Swiss Ephemeris notebook (Pune chart — the final,
complete chart with Planet / Longitude / Zodiac / House data).

No astronomical values, planetary longitudes, house placements,
or zodiac signs are recalculated, modified, or invented here.
This script only restyles presentation: cover page, typography,
table design, chart layout, and page footer/numbering.

Run:  python3 build_astrol_report.py
Output: Astrol_Astrology_Report.pdf
-----------------------------------------------------------------
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    Table, TableStyle, Image, PageBreak, HRFlowable, NextPageTemplate
)
from reportlab.pdfgen import canvas
from datetime import datetime

# ===================================================================
# 1. SOURCE DATA — taken verbatim from the existing notebook/PDF.
#    (Pune chart: the final, complete chart with Zodiac + House data)
# ===================================================================

BIRTH_DETAILS = {
    "Name": "Aditya Tarapur",
    "Date of Birth": "31 July 2007",
    "Birth Time": "10:30 AM",
    "Birth Place": "Pune, Maharashtra, India",
}

ASCENDANT_DEGREES = "262.43°"  # Ascendant (Lagna) for Pune, from source PDF

PLANET_DATA = [
    # Planet,   Longitude,  Zodiac,        House
    ("Sun",     "127.86°",  "Leo",          "8"),
    ("Moon",    "325.83°",  "Aquarius",     "2"),
    ("Mercury", "112.05°",  "Cancer",       "7"),
    ("Venus",   "152.69°",  "Virgo",        "9"),
    ("Mars",    "55.51°",   "Taurus",       "5"),
    ("Jupiter", "250.00°",  "Sagittarius",  "12"),
    ("Saturn",  "145.82°",  "Leo",          "8"),
    ("Rahu",    "338.47°",  "Pisces",       "3"),
    ("Ketu",    "158.47°",  "Virgo",        "9"),
]

CHART_IMAGE_PATH = "/home/claude/kundli_chart.png"
OUTPUT_PATH = "/mnt/user-data/outputs/Astrol_Astrology_Report.pdf"

# ===================================================================
# 2. DESIGN SYSTEM
# ===================================================================

NAVY = colors.HexColor("#1a2744")
GOLD = colors.HexColor("#b8860b")
LIGHT_GOLD = colors.HexColor("#f4ecd8")
CREAM = colors.HexColor("#fdfaf3")
SLATE = colors.HexColor("#4a4a4a")
ROW_ALT = colors.HexColor("#f6f2e9")

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle", fontName="Helvetica-Bold", fontSize=40,
    leading=46, textColor=NAVY, alignment=TA_CENTER, spaceAfter=6,
))
styles.add(ParagraphStyle(
    name="CoverSubtitle", fontName="Helvetica", fontSize=15,
    leading=20, textColor=GOLD, alignment=TA_CENTER, spaceAfter=4,
))
styles.add(ParagraphStyle(
    name="CoverMeta", fontName="Helvetica", fontSize=10.5,
    leading=16, textColor=SLATE, alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="SectionHeading", fontName="Helvetica-Bold", fontSize=17,
    leading=22, textColor=NAVY, spaceBefore=6, spaceAfter=10,
))
styles.add(ParagraphStyle(
    name="SubHeading", fontName="Helvetica-Bold", fontSize=11.5,
    leading=15, textColor=GOLD, spaceBefore=2, spaceAfter=8,
))
styles.add(ParagraphStyle(
    name="BodyText2", fontName="Helvetica", fontSize=10, leading=15,
    textColor=SLATE, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="LabelText", fontName="Helvetica-Bold", fontSize=9.5,
    leading=14, textColor=NAVY,
))
styles.add(ParagraphStyle(
    name="ValueText", fontName="Helvetica", fontSize=10, leading=14,
    textColor=SLATE,
))
styles.add(ParagraphStyle(
    name="SummaryBullet", fontName="Helvetica", fontSize=10.5,
    leading=18, textColor=SLATE, leftIndent=14,
))

# ===================================================================
# 3. HEADER / FOOTER (drawn on every page after the cover)
# ===================================================================

def draw_footer(c: canvas.Canvas, doc):
    c.saveState()
    page_width, page_height = letter

    # Footer divider line
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.8)
    c.line(0.75 * inch, 0.62 * inch, page_width - 0.75 * inch, 0.62 * inch)

    # Footer text block
    c.setFont("Helvetica-Bold", 8.5)
    c.setFillColor(NAVY)
    c.drawCentredString(page_width / 2, 0.46 * inch, "Astrol")
    c.setFont("Helvetica", 7.5)
    c.setFillColor(SLATE)
    c.drawCentredString(page_width / 2, 0.34 * inch, "Generated using Swiss Ephemeris")

    # Page number
    c.setFont("Helvetica", 8)
    c.setFillColor(SLATE)
    c.drawRightString(page_width - 0.75 * inch, 0.46 * inch, f"Page {doc.page}")

    # Slim header rule + running title (skip cover page)
    if doc.page > 1:
        c.setStrokeColor(LIGHT_GOLD)
        c.setLineWidth(0.6)
        c.line(0.75 * inch, page_height - 0.65 * inch, page_width - 0.75 * inch, page_height - 0.65 * inch)
        c.setFont("Helvetica", 8)
        c.setFillColor(GOLD)
        c.drawString(0.75 * inch, page_height - 0.55 * inch, "ASTROL — GENERATED ASTROLOGY REPORT")

    c.restoreState()


def draw_cover_background(c: canvas.Canvas, doc):
    c.saveState()
    page_width, page_height = letter
    c.setFillColor(CREAM)
    c.rect(0, 0, page_width, page_height, stroke=0, fill=1)

    # Decorative border
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.4)
    c.rect(0.45 * inch, 0.45 * inch, page_width - 0.9 * inch, page_height - 0.9 * inch)
    c.setStrokeColor(NAVY)
    c.setLineWidth(0.6)
    c.rect(0.55 * inch, 0.55 * inch, page_width - 1.1 * inch, page_height - 1.1 * inch)

    # Minimal astrology-themed motif: a simple radiant star made of thin lines
    cx, cy = page_width / 2, page_height - 2.35 * inch
    c.setStrokeColor(GOLD)
    c.setLineWidth(1)
    import math
    for i in range(12):
        angle = math.radians(i * 30)
        x2 = cx + 0.42 * inch * math.cos(angle)
        y2 = cy + 0.42 * inch * math.sin(angle)
        c.line(cx, cy, x2, y2)
    c.setFillColor(NAVY)
    c.circle(cx, cy, 0.06 * inch, stroke=0, fill=1)

    c.restoreState()


# ===================================================================
# 4. PAGE CONTENT BUILDERS
# ===================================================================

def build_cover(story):
    story.append(Spacer(1, 1.4 * inch))
    story.append(Paragraph("ASTROL", styles["CoverTitle"]))
    story.append(Paragraph("Generated Astrology Report", styles["CoverSubtitle"]))
    story.append(Spacer(1, 0.5 * inch))
    story.append(HRFlowable(width="30%", thickness=1, color=GOLD, hAlign="CENTER"))
    story.append(Spacer(1, 0.5 * inch))

    cover_info = [
        ["Prepared for", BIRTH_DETAILS["Name"]],
        ["Birth Date", BIRTH_DETAILS["Date of Birth"]],
        ["Birth Time", BIRTH_DETAILS["Birth Time"]],
        ["Birth Place", BIRTH_DETAILS["Birth Place"]],
    ]
    t = Table(cover_info, colWidths=[1.8 * inch, 3.0 * inch], hAlign="CENTER")
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 10.5),
        ("TEXTCOLOR", (0, 0), (0, -1), NAVY),
        ("TEXTCOLOR", (1, 0), (1, -1), SLATE),
        ("ALIGN", (0, 0), (0, -1), "RIGHT"),
        ("ALIGN", (1, 0), (1, -1), "LEFT"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(t)

    story.append(Spacer(1, 1.6 * inch))
    story.append(Paragraph(
        f"Generated on {datetime.now().strftime('%d %B %Y')}",
        styles["CoverMeta"]))
    story.append(Paragraph("Powered by Swiss Ephemeris", styles["CoverMeta"]))
    story.append(NextPageTemplate("Standard"))
    story.append(PageBreak())


def build_birth_details_page(story):
    story.append(Paragraph("Birth Details", styles["SectionHeading"]))
    story.append(HRFlowable(width="100%", thickness=0.7, color=LIGHT_GOLD))
    story.append(Spacer(1, 14))

    rows = [
        ["Name", BIRTH_DETAILS["Name"]],
        ["Date of Birth", BIRTH_DETAILS["Date of Birth"]],
        ["Birth Time", BIRTH_DETAILS["Birth Time"]],
        ["Birth Place", BIRTH_DETAILS["Birth Place"]],
        ["Ascendant (Lagna)", ASCENDANT_DEGREES],
    ]
    t = Table(rows, colWidths=[1.8 * inch, 4.0 * inch])
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 10.5),
        ("TEXTCOLOR", (0, 0), (0, -1), NAVY),
        ("TEXTCOLOR", (1, 0), (1, -1), SLATE),
        ("BACKGROUND", (0, 0), (-1, -1), CREAM),
        ("BOX", (0, 0), (-1, -1), 0.8, LIGHT_GOLD),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, LIGHT_GOLD),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
    ]))
    story.append(t)
    story.append(PageBreak())


def build_planet_table_page(story):
    story.append(Paragraph("Planetary Positions", styles["SectionHeading"]))
    story.append(HRFlowable(width="100%", thickness=0.7, color=LIGHT_GOLD))
    story.append(Spacer(1, 14))

    header = ["Planet", "Longitude", "Zodiac Sign", "House"]
    data = [header] + [list(row) for row in PLANET_DATA]

    t = Table(data, colWidths=[1.5 * inch, 1.4 * inch, 1.8 * inch, 1.1 * inch])
    table_style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 10.5),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 10),
        ("TEXTCOLOR", (0, 1), (-1, -1), SLATE),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("BOX", (0, 0), (-1, -1), 0.9, NAVY),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, LIGHT_GOLD),
        ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
        ("TEXTCOLOR", (0, 1), (0, -1), NAVY),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            table_style.append(("BACKGROUND", (0, i), (-1, i), ROW_ALT))
    t.setStyle(TableStyle(table_style))
    story.append(t)

    story.append(Spacer(1, 16))
    story.append(Paragraph(
        "Longitude values represent each planet's ecliptic position at the time "
        "of birth; house placement is derived using the Placidus house system.",
        styles["BodyText2"]))
    story.append(PageBreak())


def build_chart_page(story):
    story.append(Paragraph("North Indian Kundli Chart", styles["SectionHeading"]))
    story.append(HRFlowable(width="100%", thickness=0.7, color=LIGHT_GOLD))
    story.append(Spacer(1, 14))
    story.append(Paragraph(
        "The diamond chart below plots each planet in its calculated house, "
        "following the traditional North Indian Kundli layout.",
        styles["BodyText2"]))
    story.append(Spacer(1, 12))

    img = Image(CHART_IMAGE_PATH, width=4.6 * inch, height=4.6 * inch)
    img.hAlign = "CENTER"
    story.append(img)
    story.append(PageBreak())


def build_summary_page(story):
    story.append(Paragraph("Report Summary", styles["SectionHeading"]))
    story.append(HRFlowable(width="100%", thickness=0.7, color=LIGHT_GOLD))
    story.append(Spacer(1, 14))

    bullets = [
        f"Total planets calculated: {len(PLANET_DATA)} (Sun, Moon, Mercury, Venus, Mars, "
        f"Jupiter, Saturn, Rahu, Ketu)",
        f"Ascendant (Lagna): {ASCENDANT_DEGREES}",
        "Ephemeris engine: Swiss Ephemeris (pyswisseph)",
        "House system: Placidus",
        "Kundli generation status: Successful",
        "Chart style: North Indian (diamond layout)",
    ]
    for b in bullets:
        story.append(Paragraph(f"•  {b}", styles["SummaryBullet"]))

    story.append(Spacer(1, 24))
    story.append(HRFlowable(width="100%", thickness=0.4, color=LIGHT_GOLD))
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "This summary reflects only the data already generated in the source "
        "computation. No predictive, interpretive, or remedial content has been added.",
        styles["BodyText2"]))


# ===================================================================
# 5. DOCUMENT ASSEMBLY
# ===================================================================

def main():
    doc = BaseDocTemplate(
        OUTPUT_PATH,
        pagesize=letter,
        topMargin=0.95 * inch,
        bottomMargin=0.95 * inch,
        leftMargin=0.85 * inch,
        rightMargin=0.85 * inch,
        title="Astrol - Generated Astrology Report",
        author="Astrol",
    )

    cover_frame = Frame(0.45 * inch, 0.45 * inch,
                         letter[0] - 0.9 * inch, letter[1] - 0.9 * inch,
                         id="cover")
    content_frame = Frame(doc.leftMargin, doc.bottomMargin,
                           doc.width, doc.height, id="content")

    cover_template = PageTemplate(id="Cover", frames=[cover_frame], onPage=draw_cover_background)
    standard_template = PageTemplate(id="Standard", frames=[content_frame], onPage=draw_footer)

    doc.addPageTemplates([cover_template, standard_template])

    story = []
    build_cover(story)
    build_birth_details_page(story)
    build_planet_table_page(story)
    build_chart_page(story)
    build_summary_page(story)

    doc.build(story)
    print(f"Report generated: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
