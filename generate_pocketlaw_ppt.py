"""
PocketLaw - Updated Major Project Presentation Generator (Group G30, GNDEC Ludhiana)
Generates PocketLaw_G30_Final.pptx aligned with the live codebase and Vercel deployment.

Usage:
    pip install python-pptx
    python generate_pocketlaw_ppt.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE


# PocketLaw Brand Palette (from frontend/src/App.css)
NAVY = RGBColor(0x0F, 0x17, 0x2A)       # #0F172A Midnight Navy
NAVY_CARD = RGBColor(0x1E, 0x29, 0x3B)  # #1E293B Elevated Dark Card
NAVY_BORDER = RGBColor(0x33, 0x41, 0x55)
GOLD = RGBColor(0xD4, 0xA8, 0x53)       # #D4A853 Legal Gold
GOLD_DARK = RGBColor(0xA8, 0x7B, 0x22)  # #A87B22 Deep Gold
BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)   # #F8FAFC Clean Slate
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CARD_ALT = RGBColor(0xF1, 0xF5, 0xF9)   # #F1F5F9
INK = RGBColor(0x0F, 0x17, 0x2A)
INK2 = RGBColor(0x33, 0x41, 0x55)
MUTED = RGBColor(0x64, 0x74, 0x8B)
LIGHT_MUTED = RGBColor(0x94, 0xA3, 0xB8)
BORDER_LIGHT = RGBColor(0xE2, 0xE8, 0xF0)
GREEN = RGBColor(0x15, 0x80, 0x3D)
GREEN_SOFT = RGBColor(0xDC, 0xFC, 0xE7)
RED = RGBColor(0xB9, 0x1C, 0x1C)
BLUE = RGBColor(0x03, 0x69, 0xA1)

FONT_FAMILY = "Calibri"


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill_color, border_color=None, border_pt=1.0, rounded=True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded and len(shape.adjustments) > 0:
        shape.adjustments[0] = 0.04
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(border_pt)
    else:
        shape.line.fill.background()
    return shape


def add_text(
    slide, left, top, width, height, text,
    size=14, bold=False, italic=False, color=INK,
    align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.18
):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)

    lines = text.split("\n")
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        if i > 0:
            p.space_before = Pt(3)
        run = p.add_run()
        run.text = line
        run.font.name = FONT_FAMILY
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = color
    return tb


def add_slide_header(slide, eyebrow, title, dark=False, slide_num=None):
    # Top accent line
    add_rect(slide, 0, 0, 13.333, 0.07, GOLD, rounded=False)

    # Eyebrow pill
    eyebrow_color = GOLD if dark else GOLD_DARK
    add_text(slide, 0.7, 0.35, 10.5, 0.3, eyebrow.upper(), size=11, bold=True, color=eyebrow_color)

    # Title
    title_color = WHITE if dark else INK
    add_text(slide, 0.7, 0.62, 11.8, 0.55, title, size=26, bold=True, color=title_color)

    # Subtle divider
    div_color = NAVY_BORDER if dark else BORDER_LIGHT
    add_rect(slide, 0.7, 1.24, 11.933, 0.02, div_color, rounded=False)

    # Footer
    footer_color = LIGHT_MUTED if dark else MUTED
    add_text(
        slide, 0.7, 7.05, 9.5, 0.3,
        "PocketLaw · Group G30 (2302591, 2302612, 2302625) · GNDEC Ludhiana",
        size=10, color=footer_color
    )
    if slide_num is not None:
        add_text(slide, 11.5, 7.05, 1.133, 0.3, f"{slide_num} / 11", size=10, bold=True, color=footer_color, align=PP_ALIGN.RIGHT)


def build_presentation(output_path="PocketLaw_G30_Final.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ── SLIDE 1: COVER ────────────────────────────────────────────────────────
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, NAVY)
    add_rect(s1, 0, 0, 13.333, 0.1, GOLD, rounded=False)

    # Group pill
    add_rect(s1, 0.85, 0.85, 5.2, 0.42, NAVY_CARD, border_color=GOLD, border_pt=1.0)
    add_text(
        s1, 0.95, 0.91, 5.0, 0.3,
        "B.TECH MAJOR PROJECT · CSE · GROUP G30",
        size=12, bold=True, color=GOLD, align=PP_ALIGN.CENTER
    )

    add_text(s1, 0.85, 1.65, 11.6, 1.0, "PocketLaw", size=54, bold=True, color=WHITE)
    add_text(s1, 0.85, 2.65, 11.6, 0.6, "Type Your Problem, Get Your Legal Rights.", size=24, bold=True, color=GOLD)
    add_text(
        s1, 0.85, 3.35, 10.8, 0.65,
        "AI-Powered Indian Legal Intelligence, Supreme Court Precedent Retrieval (TF-IDF RAG), Survival Guidance & Document Drafter",
        size=15, color=LIGHT_MUTED
    )

    # Live URL pill
    add_rect(s1, 0.85, 4.15, 5.3, 0.44, NAVY_CARD, border_color=NAVY_BORDER)
    add_text(s1, 1.02, 4.22, 5.0, 0.3, "Live Deployment:  https://pocket-law.vercel.app/", size=13, bold=True, color=WHITE)

    # Team Member Cards
    members = [
        ("Khushpreet Kaur", "Roll No: 2302591 · Frontend & UI/UX"),
        ("Mohd Shehzad", "Roll No: 2302612 · Backend, NLP & RAG"),
        ("Neha Mehta", "Roll No: 2302625 · Database & Security"),
    ]
    for idx, (name, role) in enumerate(members):
        x = 0.85 + idx * 3.95
        add_rect(s1, x, 5.05, 3.75, 1.15, NAVY_CARD, border_color=NAVY_BORDER)
        add_rect(s1, x, 5.05, 3.75, 0.06, GOLD, rounded=False)
        add_text(s1, x + 0.18, 5.22, 3.4, 0.38, name, size=16, bold=True, color=WHITE)
        add_text(s1, x + 0.18, 5.62, 3.4, 0.45, role, size=11.5, color=LIGHT_MUTED)

    add_text(
        s1, 0.85, 6.55, 11.6, 0.45,
        "Project Guide: Dr. Hardeep Singh Kang   |   Guru Nanak Dev Engineering College (GNDEC), Ludhiana",
        size=13, bold=True, color=GOLD
    )

    # ── SLIDE 2: INTRODUCING POCKETLAW ────────────────────────────────────────
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, BG_LIGHT)
    add_slide_header(s2, "Introducing PocketLaw", "Legal Clarity in Everyday Language", dark=False, slide_num=2)

    intro_cards = [
        ("01 · Multilingual & Voice Input",
         "Describe grievances in plain English, Hindi, Punjabi, Urdu, or Hinglish via text or browser Web Speech voice input — no legal jargon required."),
        ("02 · Grounded Law & Case Matching",
         "Maps problems across 12 legal domains & 15 Indian statutes (including BNS 2023, BNSS 2023, BSA 2023) plus 148 Supreme Court judgments."),
        ("03 · Survival Steps & Document Drafts",
         "Provides step-by-step action checklists, emergency helplines (15100, 1930, 1915), and court-ready Word (.docx) legal document drafts."),
    ]
    for i, (heading, body) in enumerate(intro_cards):
        x = 0.7 + i * 4.05
        add_rect(s2, x, 1.6, 3.83, 3.45, WHITE, border_color=BORDER_LIGHT)
        add_rect(s2, x, 1.6, 3.83, 0.08, GOLD, rounded=False)
        add_text(s2, x + 0.22, 1.88, 3.4, 0.6, heading, size=17, bold=True, color=INK)
        add_text(s2, x + 0.22, 2.55, 3.4, 2.2, body, size=13.5, color=INK2, line_spacing=1.3)

    add_rect(s2, 0.7, 5.4, 11.933, 1.25, NAVY, border_color=GOLD, border_pt=1.2)
    add_text(
        s2, 1.0, 5.65, 11.3, 0.8,
        "\"PocketLaw bridges the gap between complex Indian legal codes and ordinary citizens — delivering verified statutes, Supreme Court precedents, survival checklists, and ready-to-edit legal drafts in seconds.\"",
        size=15, italic=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE
    )

    # ── SLIDE 3: PROBLEM STATEMENT ────────────────────────────────────────────
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, BG_LIGHT)
    add_slide_header(s3, "Challenge", "The Problem Common Citizens Face", dark=False, slide_num=3)

    problems = [
        ("Inaccessible Legal Language", RED,
         "• Statutes and court rulings use dense legal terminology.\n• Citizens do not know which section applies (e.g., BNS 318 vs IPC 420 or CPA 2019 Sec 35).\n• Transition to new July 2024 criminal codes (BNS/BNSS/BSA) adds further confusion."),
        ("AI Hallucinations & Scattered Info", GOLD_DARK,
         "• Search engines return noisy blogs and conflicting forum advice.\n• Generic LLMs often hallucinate case citations or cite repealed colonial laws (IPC/CrPC).\n• No deterministic grounding in authentic Supreme Court records."),
        ("Panic Without Actionable Guidance", BLUE,
         "• During fraud, eviction, or unpaid wages, citizens lack clear step-by-step checklists.\n• Victims miss urgent windows (e.g., 1930 cyber freeze) or right helplines.\n• Formatting formal FIRs, Legal Notices, or Affidavits is error-prone."),
    ]
    for i, (heading, bar_col, body) in enumerate(problems):
        x = 0.7 + i * 4.05
        add_rect(s3, x, 1.6, 3.83, 3.85, WHITE, border_color=BORDER_LIGHT)
        add_rect(s3, x, 1.6, 3.83, 0.08, bar_col, rounded=False)
        add_text(s3, x + 0.22, 1.85, 3.4, 0.55, heading, size=17, bold=True, color=INK)
        add_text(s3, x + 0.22, 2.48, 3.4, 2.75, body, size=13, color=INK2, line_spacing=1.32)

    add_rect(s3, 0.7, 5.75, 11.933, 0.9, CARD_ALT, border_color=BORDER_LIGHT)
    add_text(
        s3, 0.95, 5.9, 11.4, 0.6,
        "Core Gap Addressed: Ordinary citizens need an accurate, free, offline-resilient platform connecting everyday problems directly to Indian statutes, Supreme Court precedents, next steps, and formal drafts.",
        size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE
    )

    # ── SLIDE 4: PROJECT OBJECTIVES ───────────────────────────────────────────
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, NAVY)
    add_slide_header(s4, "Project Objectives", "Four Core Engineering Objectives", dark=True, slide_num=4)

    objectives = [
        ("01 · AI Law Matcher (Problem Understanding)",
         "Build an intuitive multilingual UI (EN/HI/PA/UR/Hinglish + voice input) that classifies everyday grievances across 12 legal domains and maps them to 15 Indian statutes including BNS, BNSS, and BSA 2023."),
        ("02 · Grounded Judicial Precedent Retrieval (RAG)",
         "Implement a deterministic 15,000-D TF-IDF & Cosine Similarity vector search over 2,290 Supreme Court judgment chunks (148 cases), paired with grounded Gemini synthesis and offline fallback."),
        ("03 · Interactive Legal Survival Steps",
         "Surface practical, progress-tracked action checklists, citizen rights, statutory timelines, and verified emergency helplines (NALSA 15100, Cyber Crime 1930, Consumer 1915, 112)."),
        ("04 · Automated Document Drafter & Persistence",
         "Provide form-based legal drafting (FIR, Legal Notice, Affidavit, Consumer Complaint) with live preview, print-to-PDF, and .docx downloads backed by SQLite (WAL) & JWT auth."),
    ]
    for i, (title, desc) in enumerate(objectives):
        col = i % 2
        row = i // 2
        x = 0.7 + col * 6.1
        y = 1.6 + row * 2.55
        add_rect(s4, x, y, 5.83, 2.28, NAVY_CARD, border_color=NAVY_BORDER)
        add_rect(s4, x, y, 0.09, 2.28, GOLD, rounded=False)
        add_text(s4, x + 0.25, y + 0.2, 5.35, 0.45, title, size=16.5, bold=True, color=GOLD)
        add_text(s4, x + 0.25, y + 0.72, 5.35, 1.4, desc, size=13, color=WHITE, line_spacing=1.28)

    # ── SLIDE 5: IMPLEMENTED PLATFORM FEATURES ────────────────────────────────
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, BG_LIGHT)
    add_slide_header(s5, "Platform Features", "Verified Features Implemented in PocketLaw", dark=False, slide_num=5)

    features = [
        ("5-Language + Voice Input", "English, Hindi, Punjabi, Urdu & Hinglish UI + Web Speech API voice query & Read Aloud."),
        ("TF-IDF RAG + Hybrid AI", "15,000-D TF-IDF search over 2,290 SC chunks + Gemini grounded summary & offline fallback."),
        ("Modern Indian Codes (2024)", "15 indexed statutes including BNS 2023, BNSS 2023, BSA 2023, CPA 2019, IT Act & RERA."),
        ("Survival Checklists", "Interactive step-by-step action tracker, legal rights, and instant helpline contacts."),
        ("Automated .docx Drafter", "Live preview, print, & Word (.docx) export for FIR, Legal Notice, Affidavit & Consumer Complaint."),
        ("Case & Deep Search", "Browse 148 SC judgments (1996–2024) by category/outcome, bookmark cases & inspect passages."),
        ("Analytics & RAG Eval", "Chart.js Case Intelligence Dashboard with live /api/rag/eval Precision/MRR benchmarks."),
        ("Secure User Accounts", "PBKDF2-SHA256 hashing, HS256 JWT auth, saved drafts, bookmarks & consultation reports."),
    ]
    for i, (ftitle, fdesc) in enumerate(features):
        col = i % 4
        row = i // 4
        x = 0.7 + col * 3.04
        y = 1.65 + row * 2.55
        add_rect(s5, x, y, 2.82, 2.28, WHITE, border_color=BORDER_LIGHT)
        add_rect(s5, x, y, 2.82, 0.07, GOLD if row == 0 else NAVY, rounded=False)
        add_text(s5, x + 0.18, y + 0.22, 2.46, 0.48, ftitle, size=14.5, bold=True, color=INK)
        add_text(s5, x + 0.18, y + 0.76, 2.46, 1.35, fdesc, size=12, color=INK2, line_spacing=1.25)

    # ── SLIDE 6: HOW IT WORKS (REAL-WORLD EXAMPLE) ────────────────────────────
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, BG_LIGHT)
    add_slide_header(s6, "How It Works · Live Walkthrough", "Scenario: Landlord Refuses to Return Security Deposit", dark=False, slide_num=6)

    steps_flow = [
        ("1. DESCRIBE", "Plain Input / Voice",
         "Citizen types or speaks: \"Landlord not returning security deposit\" in English, Hindi, Punjabi, Urdu, or Hinglish."),
        ("2. CLASSIFY & RETRIEVE", "KB + TF-IDF Search",
         "detect_problem() classifies query as 'landlord'; TF-IDF Cosine Similarity retrieves top SC tenancy chunks (tau >= 0.05)."),
        ("3. MATCH & SYNTHESIZE", "Statutes + Hybrid AI",
         "Matches Transfer of Property Act Sec 106, Model Tenancy Act & BNS Sec 318. Gemini (or offline fallback) synthesizes guidance."),
        ("4. ACT & DRAFT", "Steps + Legal Notice",
         "Displays 4-step survival checklist, NALSA 15100 / 1915 helplines, and pre-fills a Sec 80 CPC Legal Notice (.docx) ready to print/send."),
    ]
    for i, (step_tag, step_sub, step_body) in enumerate(steps_flow):
        x = 0.7 + i * 3.05
        add_rect(s6, x, 1.7, 2.8, 3.65, WHITE, border_color=GOLD if i == 3 else BORDER_LIGHT, border_pt=1.5 if i == 3 else 1.0)
        add_rect(s6, x, 1.7, 2.8, 0.55, NAVY, rounded=False)
        add_text(s6, x + 0.15, 1.78, 2.5, 0.35, step_tag, size=13, bold=True, color=GOLD, align=PP_ALIGN.CENTER)
        add_text(s6, x + 0.18, 2.4, 2.44, 0.38, step_sub, size=14.5, bold=True, color=INK)
        add_text(s6, x + 0.18, 2.85, 2.44, 2.3, step_body, size=12.5, color=INK2, line_spacing=1.28)
        if i < 3:
            add_text(s6, x + 2.8, 3.2, 0.25, 0.4, "→", size=18, bold=True, color=GOLD_DARK, align=PP_ALIGN.CENTER)

    add_rect(s6, 0.7, 5.7, 11.933, 0.92, GREEN_SOFT, border_color=GREEN, border_pt=1.0)
    add_text(
        s6, 0.95, 5.85, 11.4, 0.62,
        "Out-of-Domain Safety Guard: Non-legal or fictional prompts (e.g., FANTASY_WORDS filter) are cleanly flagged before retrieval — preventing irrelevant legal advice.",
        size=13, bold=True, color=GREEN, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE
    )

    # ── SLIDE 7: VERIFIED TECHNOLOGY STACK ────────────────────────────────────
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, NAVY)
    add_slide_header(s7, "Technology Stack", "Verified Stack (package.json & requirements.txt)", dark=True, slide_num=7)

    cols = [
        ("Frontend · React 18 SPA",
         "• React 18.2.0 + react-scripts 5.0.1 (CRA)\n• React Router DOM 6.20 (11 routes)\n• Axios 1.6 (JWT & retry interceptors)\n• Chart.js 4.4 + react-chartjs-2\n• Custom CSS3 Design System (Light/Dark)\n• Web Speech API (Voice In & Read Aloud)\n• Lucide React & Font Awesome 6.5"),
        ("Backend & AI · Python Flask",
         "• Python 3.10+ & Flask (>=3.0) + Gunicorn\n• Scikit-learn TfidfVectorizer (15,000-D)\n• SciPy CSR Sparse Matrix + Cosine Sim\n• Google Generative AI (Gemini failover)\n• Deterministic Offline Extractive Fallback\n• DuckDuckGo HTML Search (Web / Both)\n• pdfplumber & pypdf (PDF ingestion)"),
        ("Database, Docs & Hosting",
         "• SQLite 3 (WAL Mode + Foreign Keys)\n• SQLAlchemy 2.0 ORM (5 tables)\n• PBKDF2-SHA256 + HS256 JWT Auth\n• python-docx (.docx downloads)\n• ReportLab (PDF generator module)\n• Vercel Hosting (vercel.json rewrites)\n• 17 unittest unit/integration tests"),
    ]
    for i, (ctitle, cbody) in enumerate(cols):
        x = 0.7 + i * 4.05
        add_rect(s7, x, 1.65, 3.83, 4.95, NAVY_CARD, border_color=NAVY_BORDER)
        add_rect(s7, x, 1.65, 3.83, 0.56, GOLD, rounded=False)
        add_text(s7, x + 0.18, 1.75, 3.47, 0.38, ctitle, size=15, bold=True, color=NAVY)
        add_text(s7, x + 0.2, 2.4, 3.43, 4.0, cbody, size=13, color=WHITE, line_spacing=1.42)

    # ── SLIDE 8: SYSTEM ARCHITECTURE & DATABASE SCHEMA ────────────────────────
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, BG_LIGHT)
    add_slide_header(s8, "System Design", "Layered Architecture & SQLite (WAL) Relational Schema", dark=False, slide_num=8)

    arch_boxes = [
        ("React 18 SPA", "Voice/Text Query\n5 Languages"),
        ("Flask Gateway", "JWT Auth + CORS\nREST Endpoints"),
        ("NLP & RAG Core", "15,000-D TF-IDF\nCosine (tau>=0.05)"),
        ("Hybrid Synthesis", "Gemini Grounded\nOR Offline Fallback"),
        ("Persistence & Docs", "SQLite WAL + ORM\npython-docx / PDF"),
    ]
    for i, (atitle, asub) in enumerate(arch_boxes):
        x = 0.7 + i * 2.44
        add_rect(s8, x, 1.6, 2.18, 1.35, NAVY, border_color=GOLD)
        add_text(s8, x + 0.1, 1.75, 1.98, 0.35, atitle, size=13, bold=True, color=GOLD, align=PP_ALIGN.CENTER)
        add_text(s8, x + 0.1, 2.15, 1.98, 0.65, asub, size=11, color=WHITE, align=PP_ALIGN.CENTER)
        if i < 4:
            add_text(s8, x + 2.18, 2.05, 0.26, 0.35, "→", size=16, bold=True, color=GOLD_DARK, align=PP_ALIGN.CENTER)

    add_text(s8, 0.7, 3.22, 11.9, 0.35, "Normalized Database Tables in pocketlaw.db (SQLAlchemy ORM + PRAGMA journal_mode=WAL + foreign_keys=ON):", size=13.5, bold=True, color=INK)

    tables = [
        ("users", "id (PK), user_id (UK), email (UK), password_hash (PBKDF2), name, bio, avatar_url, role"),
        ("chat_sessions", "id (PK), session_id (UK), user_id (FK), title, category, created_at, updated_at"),
        ("chat_messages", "id (PK), session_id (FK), user_id (FK), role, message, response_preview, category, mode, meta_json"),
        ("saved_documents", "id (PK), doc_id (UK), user_id (FK), doc_type, title, form_payload (JSON), rendered_content"),
        ("case_bookmarks", "id (PK), user_id (FK), case_id, case_type, year, summary, notes, created_at"),
    ]
    for i, (tname, tcols) in enumerate(tables):
        y = 3.68 + i * 0.62
        add_rect(s8, 0.7, y, 2.4, 0.52, NAVY, border_color=NAVY)
        add_text(s8, 0.8, y + 0.1, 2.2, 0.32, tname, size=12.5, bold=True, color=GOLD, align=PP_ALIGN.CENTER)
        add_rect(s8, 3.15, y, 9.48, 0.52, WHITE, border_color=BORDER_LIGHT)
        add_text(s8, 3.3, y + 0.1, 9.2, 0.32, tcols, size=11.5, color=INK2)

    # ── SLIDE 9: EMPIRICAL EVALUATION & TESTING ───────────────────────────────
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, BG_LIGHT)
    add_slide_header(s9, "Evaluation & Testing", "Academic RAG Metrics (/api/rag/eval) & Test Suite", dark=False, slide_num=9)

    kpis = [
        ("90.0%", "Mean Precision @ 3", GREEN),
        ("84.0%", "Mean Precision @ 5", GREEN),
        ("0.92", "Mean Reciprocal Rank", GOLD_DARK),
        ("41.6 ms", "Avg Retrieval Latency", BLUE),
        ("99.08%", "CSR Matrix Sparsity", INK),
    ]
    for i, (val, lbl, col) in enumerate(kpis):
        x = 0.7 + i * 2.43
        add_rect(s9, x, 1.65, 2.22, 1.65, WHITE, border_color=BORDER_LIGHT)
        add_rect(s9, x, 1.65, 2.22, 0.08, col, rounded=False)
        add_text(s9, x + 0.1, 1.95, 2.02, 0.65, val, size=28, bold=True, color=col, align=PP_ALIGN.CENTER)
        add_text(s9, x + 0.1, 2.68, 2.02, 0.45, lbl, size=12, bold=True, color=INK2, align=PP_ALIGN.CENTER)

    add_rect(s9, 0.7, 3.65, 5.83, 3.0, WHITE, border_color=BORDER_LIGHT)
    add_text(s9, 0.92, 3.85, 5.4, 0.4, "Corpus & Retrieval Calibration", size=16, bold=True, color=INK)
    add_text(
        s9, 0.92, 4.32, 5.4, 2.15,
        "• Corpus: 148 Supreme Court judgments (1996–2024) split into 2,290 passages.\n"
        "• Index: 15,000-D TF-IDF vocabulary stored in SciPy CSR sparse matrix.\n"
        "• Calibration: Cosine threshold tau = 0.05 avoids high-dimensional false negatives.\n"
        "• Stopword & OOD Guard: Filters pronoun-only and non-legal queries cleanly.",
        size=12.5, color=INK2, line_spacing=1.35
    )

    add_rect(s9, 6.8, 3.65, 5.83, 3.0, WHITE, border_color=BORDER_LIGHT)
    add_text(s9, 7.02, 3.85, 5.4, 0.4, "Automated Verification (test_pocketlaw.py)", size=16, bold=True, color=INK)
    add_text(
        s9, 7.02, 4.32, 5.4, 2.15,
        "• 17 automated unittest cases covering core modules and API endpoints:\n"
        "• Database Tests: SQLite WAL mode, PBKDF2 auth, document & bookmark CRUD.\n"
        "• AI & RAG Tests: BNS/BNSS/BSA 2023 presence, /api/rag/eval, OOD handling.\n"
        "• Document Tests: ReportLab PDF & python-docx generation (special chars safe).",
        size=12.5, color=INK2, line_spacing=1.35
    )

    # ── SLIDE 10: DEVELOPMENT WORKFLOW & FUTURE SCOPE ─────────────────────────
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, BG_LIGHT)
    add_slide_header(s10, "Workflow & Roadmap", "Iterative SDLC & Verified Future Enhancements", dark=False, slide_num=10)

    sdlc = [
        ("1. Analysis", "Citizen legal pain points & BNS/BNSS mapping"),
        ("2. Corpus & DB", "148 SC PDFs chunked; SQLite WAL schema"),
        ("3. RAG & AI", "15,000-D TF-IDF + Gemini/fallback pipeline"),
        ("4. Full-Stack", "React 18 SPA + Flask API + .docx generator"),
        ("5. Test & Deploy", "17 unittest checks + Vercel production"),
    ]
    for i, (st, sd) in enumerate(sdlc):
        x = 0.7 + i * 2.44
        add_rect(s10, x, 1.6, 2.22, 1.35, CARD_ALT, border_color=BORDER_LIGHT)
        add_text(s10, x + 0.12, 1.75, 1.98, 0.35, st, size=13.5, bold=True, color=GOLD_DARK, align=PP_ALIGN.CENTER)
        add_text(s10, x + 0.12, 2.15, 1.98, 0.65, sd, size=11.5, color=INK2, align=PP_ALIGN.CENTER)

    add_text(s10, 0.7, 3.25, 11.9, 0.35, "Future Enhancements (Planned Post-Viva Roadmap — Separate from Implemented Features):", size=14, bold=True, color=INK)

    future = [
        ("Dense Semantic Embeddings", "Combine Sentence-BERT / Legal-BERT with TF-IDF for deeper conceptual matching across paraphrased queries."),
        ("High Court & State Laws", "Expand beyond 148 SC judgments to High Court rulings and State-specific Rent Control & Municipal Acts."),
        ("Cloud PostgreSQL & Lawyer Aid", "Switch SQLAlchemy URI to managed PostgreSQL for serverless durability and integrate a verified DLSA / advocate directory."),
        ("Mobile Apps & Direct PDF Toggle", "Build native Android/iOS apps and expose the existing backend ReportLab PDF output as a UI download toggle."),
    ]
    for i, (ft, fd) in enumerate(future):
        col = i % 2
        row = i // 2
        x = 0.7 + col * 6.1
        y = 3.72 + row * 1.6
        add_rect(s10, x, y, 5.83, 1.4, WHITE, border_color=BORDER_LIGHT)
        add_rect(s10, x, y, 0.08, 1.4, GOLD, rounded=False)
        add_text(s10, x + 0.22, y + 0.15, 5.4, 0.35, ft, size=14.5, bold=True, color=INK)
        add_text(s10, x + 0.22, y + 0.55, 5.4, 0.75, fd, size=12, color=INK2, line_spacing=1.25)

    # ── SLIDE 11: THANK YOU ───────────────────────────────────────────────────
    s11 = prs.slides.add_slide(blank)
    set_bg(s11, NAVY)
    add_rect(s11, 0, 0, 13.333, 0.1, GOLD, rounded=False)

    add_text(s11, 0.85, 1.4, 11.6, 0.9, "Thank You!", size=50, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(s11, 0.85, 2.35, 11.6, 0.5, "PocketLaw — Type Your Problem, Get Your Legal Rights", size=22, bold=True, color=GOLD, align=PP_ALIGN.CENTER)

    add_rect(s11, 3.65, 3.15, 6.03, 0.5, NAVY_CARD, border_color=GOLD)
    add_text(s11, 3.75, 3.23, 5.83, 0.35, "Live Demo: https://pocket-law.vercel.app/", size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    add_rect(s11, 1.5, 4.1, 10.33, 1.75, NAVY_CARD, border_color=NAVY_BORDER)
    add_text(
        s11, 1.8, 4.3, 9.7, 1.35,
        "Group G30:  Khushpreet Kaur (2302591)  ·  Mohd Shehzad (2302612)  ·  Neha Mehta (2302625)\n"
        "Guide:  Dr. Hardeep Singh Kang\n"
        "Department of Computer Science & Engineering · GNDEC, Ludhiana",
        size=14.5, color=WHITE, align=PP_ALIGN.CENTER, line_spacing=1.45
    )

    add_text(
        s11, 0.85, 6.25, 11.6, 0.45,
        "We welcome your questions and live demonstration feedback.",
        size=14, italic=True, color=LIGHT_MUTED, align=PP_ALIGN.CENTER
    )

    prs.save(output_path)
    print(f"Saved updated presentation to: {output_path}")


if __name__ == "__main__":
    build_presentation()
