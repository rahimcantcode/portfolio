"""Regenerate the one-page public résumé. Requires reportlab."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate, Spacer

output = Path(__file__).resolve().parents[1] / "files" / "Rahim_Latreche_Resume.pdf"
fonts = Path("/usr/share/fonts/truetype/dejavu")
for name, filename in [("ResumeSans", "DejaVuSans.ttf"), ("ResumeSansBold", "DejaVuSans-Bold.ttf"), ("ResumeSerif", "DejaVuSerif-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(fonts / filename)))
pdfmetrics.registerFontFamily("ResumeSans", normal="ResumeSans", bold="ResumeSansBold", italic="ResumeSans", boldItalic="ResumeSansBold")
dark = colors.HexColor("#183529")
muted = colors.HexColor("#43594d")
title = ParagraphStyle("title", fontName="ResumeSerif", fontSize=25, leading=28, alignment=TA_CENTER, textColor=dark)
center = ParagraphStyle("center", fontName="ResumeSans", fontSize=9.4, leading=14, alignment=TA_CENTER, textColor=muted)
section = ParagraphStyle("section", fontName="ResumeSansBold", fontSize=10, leading=13, spaceBefore=10, spaceAfter=4, textColor=dark)
item = ParagraphStyle("item", fontName="ResumeSans", fontSize=10, leading=14.3, spaceAfter=2)
bullet = ParagraphStyle("bullet", parent=item, leftIndent=10, firstLineIndent=-9)
doc = SimpleDocTemplate(str(output), pagesize=(8.5 * inch, 11 * inch), leftMargin=44, rightMargin=44,
                        topMargin=36, bottomMargin=35, author="Abderrahim Latreche", title="Abderrahim Latreche | Public Resume")
story = [
    Paragraph("Abderrahim Latreche", title),
    Paragraph('Dallas, TX  |  <link href="mailto:alatreche@smu.edu">alatreche@smu.edu</link>  |  '
              '<link href="https://github.com/rahimcantcode">GitHub</link>  |  '
              '<link href="https://www.linkedin.com/in/abderrahimlatreche">LinkedIn</link>  |  '
              '<link href="https://rahimcantcode.github.io/portfolio/">Portfolio</link>', center),
    Spacer(1, 5), HRFlowable(width="100%", thickness=.6, color=colors.HexColor("#b6c3b8")),
]


def add_section(text):
    story.append(Paragraph(text, section))


def add_entry(heading, *points):
    story.append(KeepTogether([Paragraph(heading, item), *(Paragraph("• " + p, bullet) for p in points), Spacer(1, 3)]))


add_section("Education")
add_entry("<b>Southern Methodist University</b> | Dallas, TX",
          "M.S. Computer Science, AI/ML specialization (expected December 2026).",
          "B.S. Computer Science (AI/ML track) and B.S. Data Science, December 2025 | GPA: 3.9/4.0.",
          "North Texas Community College Scholarship, full tuition and fees.")
add_section("Experience")
add_entry("<b>CBRE SmartFM | Data Science Intern, Insights Explorer</b> | Jun–Aug 2026",
          "Built a Snowflake semantic model and verified SQL examples to ground natural-language maintenance analytics.",
          "Fixed join keys to support building-level rollups. Built a Snowpark pipeline for irregular Excel tables using structural heuristics and selective LLM assistance, and validated edge cases with test fixtures.")
add_entry("<b>SMU Senior Design | Quorra, sponsored by Toyota Financial Services</b> | Aug–Dec 2025",
          "Built and demoed a team prototype for self-service analytics with React and FastAPI, including schema exploration, query history, result previews, and export workflows.",
          "Designed schema validation for generated SQL and required user approval before applying suggested changes.")
add_entry("<b>CBRE SmartFM | Software Engineering Intern, HVAC Fault Detection</b> | Jun–Aug 2025",
          "Prepared 5M+ HVAC time-series readings for fault-detection model development and evaluation against expert rules.",
          "Designed a semantic matching workflow to align natural-language HVAC fault rules with equipment metadata.")
add_entry("<b>Southern Methodist University | Undergraduate Research, NLP</b> | Summer 2025",
          "Built a retrieval-based academic advising assistant on curated materials and evaluated intent classification and retrieval.")
add_section("Selected projects")
add_entry('<b><link href="https://github.com/rahimcantcode/biasCheck">BiasCheck</link></b> | Hugging Face, FastAPI, Next.js',
          "Built an article, paragraph, and sentence classifier with inline highlighting and a full-stack web interface.")
add_entry('<b><link href="https://github.com/rahimcantcode/IqamaTime">IqamaTime</link></b> | TypeScript, Next.js, PostgreSQL',
          "Built a Dallas-area congregation schedule app with independent source retries and validation before persistence.")
add_section("Technical skills")
add_entry("<b>Languages:</b> Python, SQL, TypeScript/JavaScript, Java, C++, R<br/>"
          "<b>AI and data:</b> Snowflake, Snowpark, LangGraph, Hugging Face, scikit-learn, RAG, PostgreSQL<br/>"
          "<b>Software:</b> React, Next.js, FastAPI, Git, Linux")
doc.build(story)
