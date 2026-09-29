"""Build the concise public portfolio resume from source-backed details."""

from html import escape
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "assets" / "Sabarish Raja Resume.pdf"
INK = colors.HexColor("#182322")
MUTED = colors.HexColor("#586765")
ACCENT = colors.HexColor("#146755")


def p(text, style):
    return Paragraph(text, style)


def link(label, url):
    return f'<link href="{escape(url, quote=True)}" color="#146755">{escape(label)}</link>'


styles = {
    "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=21, leading=24, textColor=INK, spaceAfter=5),
    "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=8.5, leading=12, textColor=MUTED, spaceAfter=12),
    "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=ACCENT, spaceBefore=13, spaceAfter=5),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=8.7, leading=12, textColor=INK, spaceAfter=5, alignment=TA_LEFT),
    "entry": ParagraphStyle("entry", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=INK, spaceBefore=5, spaceAfter=3),
    "small": ParagraphStyle("small", fontName="Helvetica", fontSize=8, leading=11, textColor=MUTED, spaceAfter=4),
}


story = [
    p("Sabarish Raja Ramesh Raja", styles["name"]),
    p("Chicago, IL  |  (872) 899-0544  |  " + link("sabarishds03@gmail.com", "mailto:sabarishds03@gmail.com") + "  |  "
      + link("LinkedIn", "https://www.linkedin.com/in/sabarishraja03/") + "  |  "
      + link("GitHub", "https://github.com/sabarishraja") + "  |  "
      + link("Portfolio", "https://www.sabarishraja.com/"), styles["contact"]),
    p("AI / ML ENGINEER", styles["section"]),
    p("Engineer building production LLM applications, data pipelines, agent workflows, and model evaluation systems. M.S. in Computer Science from Illinois Institute of Technology; two peer-reviewed ML publications.", styles["body"]),
    p("EXPERIENCE", styles["section"]),
    p("SubjectToClimate  |  AI &amp; Automation Intern  |  Feb-May 2026", styles["entry"]),
    p("Unified GA4, Google Search Console, FullStory, and Meilisearch in a Supabase/PostgreSQL analytics platform. Built a Claude natural-language-to-SQL interface with live schema introspection, structured output, and a SELECT-only database role. Automated daily OAuth data syncs and an n8n climate-news publishing workflow with human review for uncertain cases.", styles["body"]),
    p("SubjectToClimate  |  SEO &amp; Data Intern  |  Oct-Dec 2025", styles["entry"]),
    p("Built an automated KPI dashboard covering 20+ metrics across eight state hubs. Analyzed 5,000+ site-search queries to inform search and content priorities.", styles["body"]),
    p("Bytecompass  |  Web Development Intern  |  Feb-May 2024", styles["entry"]),
    p("Developed responsive React interfaces and integrated REST APIs for user-management workflows.", styles["body"]),
    p("SELECTED PROJECTS", styles["section"]),
    p("StyleSense  |  React Native, Supabase, Claude", styles["entry"]),
    p("Solo-built a mobile wardrobe app that structures clothing photos with Claude Vision, filters eligible outfits in PostgreSQL, and ranks combinations using model reasoning. " + link("Product", "https://stylesense.sabarishraja.com/"), styles["body"]),
    p("Claude-Hindsight  |  TypeScript, SQLite", styles["entry"]),
    p("Published an open-source CLI that indexes AI coding-agent sessions for project briefings and instruction audits. " + link("Code", "https://github.com/sabarishraja/Claude-hindsight"), styles["body"]),
    p("Adaptive Reasoning Budget  |  Python, PyTorch, Hugging Face", styles["entry"]),
    p("Building a controlled evaluation system for accuracy versus token-use tradeoffs in small reasoning models, with budget enforcement, paired analysis, and output-quality checks. Research ongoing.", styles["body"]),
    p("Marketing-video pipeline  |  CrewAI, Pydantic, Gemini Vision, Remotion", styles["entry"]),
    p("Built an eight-agent workflow with typed handoffs, human approval gates, and visual QA for short-form marketing videos.", styles["body"]),
    p("CanterburyGPT  |  PyTorch", styles["entry"]),
    p("Implemented a GPT-style decoder-only transformer from first principles, then trained and evaluated it on a Middle English corpus. " + link("Code", "https://github.com/sabarishraja/MedievalTransformer"), styles["body"]),
    p("SKILLS", styles["section"]),
    p("Python, SQL, TypeScript, React Native, FastAPI, PostgreSQL, Supabase, PyTorch, Hugging Face, Claude API, Gemini, CrewAI, n8n, GitHub Actions, pytest", styles["body"]),
    p("EDUCATION &amp; RESEARCH", styles["section"]),
    p("M.S., Computer Science, Illinois Institute of Technology (2026, GPA 3.8)  |  B.Tech, Computer Science, SRM Institute of Science and Technology (2024, GPA 3.9)", styles["body"]),
    p("First author, " + link("Computational Efficiency of LLM Models for NLP Tweet Classification", "https://doi.org/10.1007/978-3-031-69982-5_1") + ", Springer (2024). Co-author, " + link("Ensemble Learning for Credit Card Fraud Detection", "https://doi.org/10.1063/5.0254256") + ", AIP Conference Proceedings (2025).", styles["body"]),
]


def draw_page(canvas, doc):
    canvas.setStrokeColor(colors.HexColor("#d9e0db"))
    canvas.line(0.62 * inch, 0.54 * inch, 7.88 * inch, 0.54 * inch)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(MUTED)
    canvas.drawString(0.62 * inch, 0.37 * inch, "Sabarish Raja Ramesh Raja  |  Portfolio resume  |  September 2026")


doc = BaseDocTemplate(str(OUTPUT), pagesize=letter, leftMargin=0.62 * inch,
                      rightMargin=0.62 * inch, topMargin=0.56 * inch,
                      bottomMargin=0.72 * inch, title="Sabarish Raja - AI/ML Engineer")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height,
              leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates(PageTemplate(id="resume", frames=[frame], onPage=draw_page))
doc.build(story)
print(OUTPUT)
