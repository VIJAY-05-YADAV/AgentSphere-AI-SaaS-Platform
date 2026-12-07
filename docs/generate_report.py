from pathlib import Path
from xml.sax.saxutils import escape
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    HRFlowable
)

root = Path.cwd()
source = root / "docs" / "submission-report.md"
output = root / "AgentSphere_Submission_Report.pdf"

text = source.read_text(encoding="utf-8")
styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle", parent=styles["Title"],
    fontSize=25, leading=31, alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"), spaceAfter=16
))
styles.add(ParagraphStyle(
    name="SectionHeading", parent=styles["Heading2"],
    fontSize=14, leading=18, textColor=colors.HexColor("#17365D"),
    spaceBefore=13, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="BodyCustom", parent=styles["BodyText"],
    fontSize=9, leading=13, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="SmallCustom", parent=styles["BodyText"],
    fontSize=8, leading=11, textColor=colors.grey
))

story = []
first_heading = True

for raw in text.splitlines():
    line = raw.strip()

    if not line:
        story.append(Spacer(1, 3))
        continue

    if line.startswith("```"):
        continue

    if line.startswith("# "):
        title = escape(line[2:])
        if first_heading:
            story.append(Spacer(1, 25 * mm))
            story.append(Paragraph(title, styles["CoverTitle"]))
            story.append(HRFlowable(width="75%", thickness=1,
                                    color=colors.HexColor("#4F81BD"),
                                    hAlign="CENTER"))
            story.append(Spacer(1, 12))
            first_heading = False
        else:
            story.append(Paragraph(title, styles["SectionHeading"]))
        continue

    if line.startswith("## "):
        story.append(Paragraph(escape(line[3:]), styles["SectionHeading"]))
        continue

    if line.startswith("- "):
        story.append(Paragraph(
            "&bull;&nbsp; " + escape(line[2:]),
            styles["BodyCustom"]
        ))
        continue

    if line.startswith("**") and line.endswith("**"):
        story.append(Paragraph(
            "<b>" + escape(line.strip("*")) + "</b>",
            styles["BodyCustom"]
        ))
        continue

    if line.startswith("```"):
        continue

    story.append(Paragraph(escape(line), styles["BodyCustom"]))

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(18 * mm, 12 * mm, "AgentSphere | Educational Capstone Submission")
    canvas.drawRightString(192 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(
    str(output), pagesize=A4,
    rightMargin=18 * mm, leftMargin=18 * mm,
    topMargin=18 * mm, bottomMargin=20 * mm,
    title="AgentSphere Project Submission Report",
    author="AgentSphere Project Team"
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)

print(f"PDF_CREATED={output}")
