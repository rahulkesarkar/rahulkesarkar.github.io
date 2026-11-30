from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Flowable, KeepTogether
from xml.sax.saxutils import escape

OUT = 'assets/files/Rahul_Kesarkar_AI_ML_Resume.pdf'
PAGE_W, PAGE_H = A4
LEFT = RIGHT = 41.433
WIDTH = PAGE_W - LEFT - RIGHT
NAVY = colors.HexColor('#18324B')
BODY = colors.HexColor('#161B20')
MUTED = colors.HexColor('#435466')
RULE = colors.HexColor('#7F8D99')
LIGHT_RULE = colors.HexColor('#D2D8DE')

class SectionHeader(Flowable):
    def __init__(self, title):
        super().__init__()
        self.title, self.width, self.height = title, WIDTH, 16.4
    def draw(self):
        self.canv.setFillColor(NAVY)
        self.canv.setFont('Helvetica-Bold', 9.8)
        self.canv.drawString(0, 4.0, self.title)
        self.canv.setStrokeColor(RULE)
        self.canv.setLineWidth(0.45)
        self.canv.line(0, 0.2, self.width, 0.2)

S = {
 'name': ParagraphStyle('name',fontName='Helvetica-Bold',fontSize=18.5,leading=21.8,textColor=NAVY),
 'role': ParagraphStyle('role',fontName='Helvetica-Bold',fontSize=9.2,leading=10.7,textColor=BODY),
 'contact': ParagraphStyle('contact',fontName='Helvetica',fontSize=7.2,leading=9.6,textColor=MUTED),
 'body': ParagraphStyle('body',fontName='Helvetica',fontSize=8.15,leading=9.8,textColor=BODY),
 'project_title': ParagraphStyle('project_title',fontName='Helvetica-Bold',fontSize=8.45,leading=10.9,textColor=BODY),
 'stack': ParagraphStyle('stack',fontName='Helvetica-Oblique',fontSize=7.55,leading=8.9,textColor=MUTED),
 'links': ParagraphStyle('links',fontName='Helvetica',fontSize=7.2,leading=9.5,textColor=MUTED),
 'bullet': ParagraphStyle('bullet',fontName='Helvetica',fontSize=7.75,leading=9.5,textColor=BODY,leftIndent=9,spaceAfter=1),
 'skills': ParagraphStyle('skills',fontName='Helvetica',fontSize=7.75,leading=9.35,textColor=BODY),
 'company': ParagraphStyle('company',fontName='Helvetica-Bold',fontSize=8.05,leading=9.7,textColor=BODY),
 'detail': ParagraphStyle('detail',fontName='Helvetica-Oblique',fontSize=7.75,leading=9.4,textColor=BODY),
 'exp': ParagraphStyle('exp',fontName='Helvetica',fontSize=7.75,leading=9.35,textColor=BODY,leftIndent=8),
}
def footer(c, doc):
    c.saveState()
    c.setStrokeColor(LIGHT_RULE); c.setLineWidth(.35); c.line(35.433,19.842,559.843,19.842)
    c.setFillColor(MUTED); c.setFont('Helvetica',6.5); c.drawRightString(559.8,10,'Rahul Kesarkar | 1')
    c.setTitle('Rahul Kesarkar - AI / ML Engineer Resume'); c.setAuthor('Rahul Kesarkar')
    c.setSubject('AI/ML Engineering and Software Development Resume')
    c.restoreState()

story = [
 Paragraph('Rahul Kesarkar',S['name']),
 Paragraph('AI / ML Engineer | Software Developer',S['role']),
 Paragraph('Mumbai, Maharashtra, India | +91 9667188391 | <link href="mailto:rahulkesarkar2804@gmail.com" color="#435466">rahulkesarkar2804@gmail.com</link>',S['contact']),
 Paragraph('<link href="https://linkedin.com/in/rahul-kesarkar1" color="#435466">linkedin.com/in/rahul-kesarkar1</link> | <link href="https://github.com/rahulkesarkar" color="#435466">github.com/rahulkesarkar</link> | <link href="https://rahulkesarkar.github.io/" color="#435466">rahulkesarkar.github.io</link>',S['contact']),
 Spacer(1,6.2), SectionHeader('SUMMARY'), Spacer(1,1.5),
 Paragraph('B.Tech graduate in Artificial Intelligence &amp; Machine Learning (Aug 2026) and AWS Certified Cloud Practitioner, with hands-on experience in Python development, machine learning, NLP and Generative AI. Built an end-to-end AI job-matching application integrating semantic search, RAG, vector retrieval and locally hosted LLMs. Experienced in backend development, REST APIs, data processing, software testing and MySQL.',S['body']),
 Spacer(1,4.7), SectionHeader('PROJECTS'), Spacer(1,1.5)
]
mosaic = [
 Paragraph('Mosaic - Self-Hosted Multi-Agent AI Data Analyst | 2026',S['project_title']),
 Paragraph('Python, LangGraph, Ollama, Qwen3.5 2B (Q4_K_M), MCP, PostgreSQL 18, pgvector, SQLGlot, FastAPI, React, TypeScript, Pytest, Vitest',S['stack']),
 Paragraph('Portfolio: <link href="https://rahulkesarkar.github.io/projects/mosaic.html" color="#315B78">rahulkesarkar.github.io/projects/mosaic.html</link> | Project GitHub: <link href="https://github.com/rahulkesarkar/mosaic-self-hosted-multi-agent-ai-data-analyst" color="#315B78">github.com/rahulkesarkar/mosaic-self-hosted-multi-agent-ai-data-analyst</link>',S['links']),
 Spacer(1,1.1)
]
for item in [
 'Built a six-agent LangGraph workflow using local Qwen3.5 2B inference via Ollama and MCP tools for business knowledge and PostgreSQL.',
 'Secured PostgreSQL with SQLGlot AST validation, read-only access, query limits, result caps and submitted/executed SQL provenance.',
 'Added independent evidence verification and deterministic trend checks, reconciling 23 monthly groups to 2,618 synthetic orders.',
 'Passed 9/9 defined Text-to-SQL benchmark cases; 265 backend tests and 6 frontend tests passed in database-backed CI.'
]:
 mosaic.append(Paragraph(escape(item),S['bullet'],bulletText='•'))
story.extend([KeepTogether(mosaic),Spacer(1,3.6),
 Paragraph('AI Job-Matching Agent - End-to-End AI/ML Application | 2026',S['project_title']),
 Paragraph('Python, FastAPI, Streamlit, Scikit-learn, Sentence Transformers, FAISS, Ollama, Qwen3, Pandas, NumPy, PyArrow, DuckDB, PyMuPDF, Pydantic, Pytest',S['stack']),
 Paragraph('Portfolio: <link href="https://rahulkesarkar.github.io/" color="#315B78">rahulkesarkar.github.io</link> | Project GitHub: <link href="https://github.com/rahulkesarkar/ai-job-matching-agent" color="#315B78">github.com/rahulkesarkar/ai-job-matching-agent</link>',S['links']),Spacer(1,1)])
for item in [
 'Built a Python resume-to-job matching system processing 2,500 archived job postings; parsed PDF resumes with PyMuPDF.',
 'Implemented hybrid retrieval with Scikit-learn TF-IDF, MiniLM (384-dimensional embeddings), FAISS vector search and 10,095 text chunks.',
 'Integrated Qwen3 via Ollama for local LLM inference and RAG-based analysis, with FastAPI REST APIs and a Streamlit interface.',
 'Added candidate filtering, ranking, recommendation diversification, deterministic skill-gap analysis, Pydantic validation and fallback handling; 92 Pytest tests passed.'
]:
 story.append(Paragraph(escape(item),S['body']))
story.extend([Spacer(1,4.1),SectionHeader('TECHNICAL SKILLS'),Spacer(1,1.2)])
for item in [
 '<b>Languages:</b> Python (Intermediate), Java (Intermediate), SQL, Object-Oriented Programming (OOP)',
 '<b>AI / ML:</b> Machine Learning, NLP, Generative AI, LLMs, RAG, TF-IDF, Semantic Search, Hybrid Retrieval, Text Embeddings, Sentence Transformers, FAISS, Vector Search, Recommendation Systems',
 '<b>Frameworks &amp; Libraries:</b> Scikit-learn, Pandas, NumPy, PyArrow, DuckDB, PyMuPDF, FastAPI, Streamlit, Pydantic',
 '<b>LLM &amp; Backend:</b> Ollama, Qwen3, Local LLM Inference, REST APIs, API Integration, JSON, HTTP, MySQL, Postman',
 '<b>Developer Tools &amp; Cloud:</b> Git, GitHub, GitHub Actions, Jenkins, Pytest, AWS (EC2, S3, Lambda, DynamoDB, Glue, Athena, Textract), Oracle Cloud Infrastructure'
]: story.append(Paragraph(item,S['skills']))
story.extend([Spacer(1,3.6),SectionHeader('EXPERIENCE'),Spacer(1,1.2)])
def job(company, meta, bullets):
 story.append(Paragraph(company,S['company'])); story.append(Paragraph(meta,S['detail']))
 for b in bullets: story.append(Paragraph(escape(b),S['exp'],bulletText='•'))
job('Smylestone (Jewelry Brand)','Goregaon, Mumbai | Brand Manager / Promoter | Dec 2025 - May 2026',[
 'Gathered requirements from clients and on-ground stakeholders for 15+ jewelry event stalls across 7 nearby cities and documented them as setup, merchandising and operational requirements, so each stall was delivered to client specification.',
 'Resolved client queries and on-ground issues in real time, keeping stall operations running and supporting in-event sales decisions.',
 'Prioritized setup, merchandising and customer-handling tasks across concurrent stalls to keep event delivery on track.'
])
job('SportVot','Goregaon | Volunteer Staff | Feb 2025 - Nov 2025',[
 'Coordinated scoring requirements with on-ground teams for 50+ live matches, relaying changes as they happened to keep live event delivery running smoothly.'
])
job('Decathlon Sports India','Airoli | Sports Leader | Jan 2024 - Dec 2024',[
 'Handled customer needs, sales activity and crowd operations, serving up to ~100 customers on a busy day while resolving queries on the spot and supporting store sales.'
])
job('Lotus Enterprises','Kharghar | Web Development Intern | Jun 2022 - Aug 2022',[
 'Built 2 full-scale full-stack websites with responsive front ends, REST API integration and a MySQL database, and handled debugging and optimization, gaining hands-on understanding of how front-end, APIs and databases communicate.'
])
story.extend([Spacer(1,3.5),SectionHeader('EDUCATION'),Spacer(1,1.2),
 Paragraph('<b>B.Tech, Artificial Intelligence &amp; Machine Learning</b> | Bharati Vidyapeeth, Mumbai | Aug 2023 - Aug 2026 | CGPA: 7.0/10',S['skills']),
 Paragraph('<b>Diploma, Computer Science</b> | Bharati Vidyapeeth, Mumbai | Feb 2020 - Sep 2023 | 69%',S['skills']),
 Spacer(1,3.5),SectionHeader('CERTIFICATIONS'),Spacer(1,1.2),
 Paragraph('AWS Certified Cloud Practitioner (CLF-C02) | Oracle Cloud Infrastructure Generative AI Professional | Oracle AI Foundations Associate | Fortinet Cybersecurity Fundamentals',S['skills'])])
doc=SimpleDocTemplate(OUT,pagesize=A4,leftMargin=LEFT,rightMargin=RIGHT,topMargin=31.6,bottomMargin=30,title='Rahul Kesarkar - AI / ML Engineer Resume',author='Rahul Kesarkar',subject='AI/ML Engineering and Software Development Resume')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
