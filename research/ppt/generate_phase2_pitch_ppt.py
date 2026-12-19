#!/usr/bin/env python3
"""
PipeGuard Phase 2 Deliverables Pitch Presentation Generator
Generates an executive, academic-grade 16:9 widescreen presentation (.pptx)
for presentation to research supervisors (Dr. H. Karthikeyan & Dr. Diana Jeba Jingle I).
"""

import os
import sys
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Professional Color Palette
    C_NAVY_DARK = RGBColor(10, 15, 29)      # #0A0F1D (Hero dark)
    C_NAVY_SURFACE = RGBColor(15, 23, 42)   # #0F172A
    C_SLATE_HEADER = RGBColor(15, 23, 42)   # #0F172A (Header / titles)
    C_SLATE_BODY = RGBColor(51, 65, 85)     # #334155 (Main text)
    C_SLATE_MUTED = RGBColor(100, 116, 139) # #64748B (Subtitles)
    C_BLUE = RGBColor(37, 99, 235)          # #2563EB (Primary blue)
    C_BLUE_LIGHT = RGBColor(239, 246, 255)  # #EFF6FF (Card bg light)
    C_GREEN = RGBColor(16, 185, 129)        # #10B981 (Success green)
    C_GREEN_LIGHT = RGBColor(236, 253, 245) # #ECFDF5
    C_RED = RGBColor(225, 29, 72)           # #E11D48 (Alert red)
    C_RED_LIGHT = RGBColor(255, 241, 242)   # #FFF1F2
    C_AMBER = RGBColor(217, 119, 6)         # #D97706 (Warning amber)
    C_AMBER_LIGHT = RGBColor(254, 243, 199) # #FEF3C7
    C_PURPLE = RGBColor(99, 102, 241)       # #6366F1
    C_PURPLE_LIGHT = RGBColor(238, 242, 255)# #EEF2FF
    C_BORDER = RGBColor(226, 232, 240)      # #E2E8F0
    C_WHITE = RGBColor(255, 255, 255)
    C_BG_LIGHT = RGBColor(248, 250, 252)    # #F8FAFC
    C_CYAN = RGBColor(56, 189, 248)         # #38BDF8
    C_GOLD = RGBColor(234, 179, 8)          # #EAB308

    # Helper: Slide Background
    def add_bg(slide, color):
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.color.rgb = color
        return shape

    # Helper: Standard Header with Category Tag
    def add_header(slide, tag_text, title_text, subtitle_text):
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.2))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = tag_text.upper()
        p0.font.name = "Calibri"
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = C_BLUE
        p0.space_after = Pt(2)

        p1 = tf.add_paragraph()
        p1.text = title_text
        p1.font.name = "Calibri"
        p1.font.size = Pt(22)
        p1.font.bold = True
        p1.font.color.rgb = C_SLATE_HEADER
        p1.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = subtitle_text
        p2.font.name = "Calibri"
        p2.font.size = Pt(11)
        p2.font.color.rgb = C_SLATE_MUTED

        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.65), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = C_BORDER
        line.line.color.rgb = C_BORDER

    # Helper: Rounded Card
    def add_card(slide, left, top, width, height, bg_color=C_WHITE, border_color=C_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # Helper: Speaker Notes
    def add_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (Academic Prestige Navy)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    add_bg(s1, C_NAVY_DARK)

    # University Bar
    pill = add_card(s1, Inches(0.8), Inches(0.55), Inches(11.733), Inches(0.42), bg_color=RGBColor(30, 41, 59), border_color=RGBColor(51, 65, 85))
    ptf = pill.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pp.text = "CHRIST (DEEMED TO BE UNIVERSITY), BANGALORE  |  DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING"
    pp.font.name = "Calibri"
    pp.font.size = Pt(10)
    pp.font.bold = True
    pp.font.color.rgb = C_CYAN

    # Title & Subtitle Box
    tb_title = s1.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.733), Inches(2.2))
    ttf = tb_title.text_frame
    ttf.word_wrap = True
    tp = ttf.paragraphs[0]
    tp.text = "PipeGuard: Enterprise Data Observability & Autonomous Quarantine Platform"
    tp.font.name = "Calibri"
    tp.font.size = Pt(26)
    tp.font.bold = True
    tp.font.color.rgb = C_WHITE
    tp.space_after = Pt(6)

    tp_sub = ttf.add_paragraph()
    tp_sub.text = "M.Tech Dissertation Phase – 2 Deliverables Pitch: Bridging Published Research into an End-to-End Enterprise System"
    tp_sub.font.name = "Calibri"
    tp_sub.font.size = Pt(13.5)
    tp_sub.font.color.rgb = C_CYAN

    # 4 Metadata Cards Across
    meta_w = Inches(2.78)
    meta_h = Inches(2.8)
    y_meta = Inches(3.7)

    # Card 1: Candidate
    c1 = add_card(s1, Inches(0.8), y_meta, meta_w, meta_h, bg_color=C_NAVY_SURFACE, border_color=RGBColor(30, 41, 59))
    tf1 = c1.text_frame
    tf1.margin_left = tf1.margin_top = Inches(0.25)
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "CANDIDATE"
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_GOLD
    p.space_after = Pt(4)
    p = tf1.add_paragraph()
    p.text = "Renold Stephen R"
    p.font.name = "Calibri"; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_WHITE
    p = tf1.add_paragraph()
    p.text = "Reg No: [student ID]\nClass: 3MTCS\nM.Tech in CSE"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.color.rgb = C_SLATE_MUTED

    # Card 2: Guidance
    c2 = add_card(s1, Inches(3.78), y_meta, meta_w, meta_h, bg_color=C_NAVY_SURFACE, border_color=RGBColor(30, 41, 59))
    tf2 = c2.text_frame
    tf2.margin_left = tf2.margin_top = Inches(0.25)
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "RESEARCH SUPERVISORS"
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_CYAN
    p.space_after = Pt(4)
    p = tf2.add_paragraph()
    p.text = "Dr. H. Karthikeyan"
    p.font.name = "Calibri"; p.font.size = Pt(12); p.font.bold = True; p.font.color.rgb = C_WHITE
    p = tf2.add_paragraph()
    p.text = "Principal Supervisor | Dept. of CSE\n\nDr. Diana Jeba Jingle I\nCo-Supervisor | Dept. of CSE"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.color.rgb = C_SLATE_MUTED

    # Card 3: Publication
    c3 = add_card(s1, Inches(6.76), y_meta, meta_w, meta_h, bg_color=C_NAVY_SURFACE, border_color=RGBColor(30, 41, 59))
    tf3 = c3.text_frame
    tf3.margin_left = tf3.margin_top = Inches(0.25)
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "PEER-REVIEWED STATUS"
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_GREEN
    p.space_after = Pt(4)
    p = tf3.add_paragraph()
    p.text = "Springer LNNS Accepted"
    p.font.name = "Calibri"; p.font.size = Pt(12.5); p.font.bold = True; p.font.color.rgb = C_WHITE
    p = tf3.add_paragraph()
    p.text = "Paper ID: 721152\nConf: ADCIS-2026\nPublishing Agreement: Signed\nAlt-Text: Submitted"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.color.rgb = C_SLATE_MUTED

    # Card 4: Phase 2 Scope
    c4 = add_card(s1, Inches(9.74), y_meta, meta_w, meta_h, bg_color=C_NAVY_SURFACE, border_color=RGBColor(30, 41, 59))
    tf4 = c4.text_frame
    tf4.margin_left = tf4.margin_top = Inches(0.25)
    tf4.word_wrap = True
    p = tf4.paragraphs[0]
    p.text = "PHASE 2 OUTCOMES"
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(4)
    p = tf4.add_paragraph()
    p.text = "3 Major Artifacts"
    p.font.name = "Calibri"; p.font.size = Pt(12.5); p.font.bold = True; p.font.color.rgb = C_WHITE
    p = tf4.add_paragraph()
    p.text = "1. Live Web App (Public URL)\n2. Airflow Provider Plugin\n3. Agent Skill (MCP Tool)\n+ Dynamic Entropy Engine"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.color.rgb = C_SLATE_MUTED

    add_notes(s1, "Good morning Respected Supervisors, Dr. Karthikeyan and Dr. Diana. Today I am presenting my Phase 2 Dissertation Deliverables Proposal for PipeGuard. In Phase 1, our research was validated through our accepted and presented paper in Springer Nature LNNS. Today, I am pitching the software engineering and systems roadmap for Phase 2 to deliver a true, reproducible enterprise platform that fulfills the university's 1/4th PhD standard.")

    # =========================================================================
    # SLIDE 2: EXECUTIVE CONTEXT & PROBLEM STATEMENT
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_bg(s2, C_BG_LIGHT)
    add_header(s2, "Dissertation Context", "The Industrial Problem: Silent Data Corruption in Cloud ETL",
               "Why traditional data quality tools fail and what makes PipeGuard a master's-level contribution")

    # 3 Column Cards
    col_w = Inches(3.78)
    col_h = Inches(4.8)
    y_col = Inches(2.0)

    # Col 1: Industry Dilemma
    card2_1 = add_card(s2, Inches(0.8), y_col, col_w, col_h, bg_color=C_WHITE)
    tf = card2_1.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "THE PRODUCTION TRAP"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_RED
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "Rule-Based Blind Spots"
    p.font.name = "Calibri"; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(10)
    p = tf.add_paragraph()
    p.text = "• Declarative rule tools (Great Expectations, Soda) rely on static univariate min/max bounds.\n\n• On subtle multi-column covariance collapse (e.g. Credit Card fraud or PCA drift), Great Expectations failed completely (Detection Rate = 0.000).\n\n• Corrupted records silently leak downstream into business dashboards and production ML models."
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.color.rgb = C_SLATE_BODY

    # Col 2: The PipeGuard Innovation
    card2_2 = add_card(s2, Inches(4.78), y_col, col_w, col_h, bg_color=C_BLUE_LIGHT, border_color=C_BLUE)
    tf = card2_2.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "THE PIPEGUARD PARADIGM"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "In-DAG Dual-Stage ML"
    p.font.name = "Calibri"; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(10)
    p = tf.add_paragraph()
    p.text = "• Stage 1 (Deterministic): Fast O(N) auto-schema, null-rate surge, and format checks.\n\n• Stage 2 (ML Ensemble): Concurrently runs Isolation Forest (spatial outliers), KS-PSI (population drift), and ADWIN (streaming mean shift).\n\n• Achieved 93% DR on fraud benchmarks with sub-second execution overhead (<0.35s per 5,000 records)."
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.color.rgb = C_SLATE_BODY

    # Col 3: The Phase 2 Imperative
    card2_3 = add_card(s2, Inches(8.76), y_col, col_w, col_h, bg_color=C_WHITE)
    tf = card2_3.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PHASE 2 MANDATE"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_GREEN
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "From Research to System"
    p.font.name = "Calibri"; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(10)
    p = tf.add_paragraph()
    p.text = "• B.Tech projects stop at running a script in VS Code with a terminal printout.\n\n• An M.Tech dissertation must deliver a reproducible, packaged, and accessible platform.\n\n• We bridge this by packaging PipeGuard into 3 distinct operational modalities: Live Web App, Native Airflow Provider, and an Autonomous Agent Skill."
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.color.rgb = C_SLATE_BODY

    add_notes(s2, "In Slide 2, we remind the committee of the core problem: modern cloud pipelines process billions of records, but subtle distribution drift and joint covariance collapses bypass declarative rule engines like Great Expectations completely. PipeGuard solves this with an in-DAG dual-stage ML ensemble. Now in Phase 2, our mandate is to transition from research experimentation into a production-grade software deliverable.")

    # =========================================================================
    # SLIDE 3: PHASE 1 VS PHASE 2 DELTA (THE DEMARCATION)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_bg(s3, C_BG_LIGHT)
    add_header(s3, "Accountability & Scope", "Phase 1 vs. Phase 2: Clear Academic Demarcation",
               "Explicit separation between completed academic research and the final engineering deliverables")

    card_w = Inches(5.72)
    card_h = Inches(4.8)

    # Left: Phase 1
    c_p1 = add_card(s3, Inches(0.8), Inches(2.0), card_w, card_h, bg_color=C_WHITE, border_color=C_GREEN)
    tf = c_p1.text_frame
    tf.margin_left = tf.margin_top = Inches(0.35)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PHASE 1 (COMPLETED & PUBLISHED)"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_GREEN
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "The Scientific & Experimental Foundation"
    p.font.name = "Calibri"; p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(12)
    p = tf.add_paragraph()
    p.text = "✔ Comprehensive Literature Review & Gap Analysis\n   Examined 40+ papers across DataOps, anomaly detection, and lakehouses.\n\n✔ Mathematical Formulation of Composite Risk Scoring\n   Calibrated static weighting: 0.35 S_struct + 0.35 S_IF + 0.20 S_PSI + 0.10 S_ADWIN.\n\n✔ Benchmark Experiments Across 4.1M+ Records\n   Evaluated over NYC Taxi (3.06M), Credit Card (284K), SMD (708K), and UCI Census.\n\n✔ 60-Run Architectural Ablation Study\n   Proved no single detector is sufficient; full ensemble is strictly required.\n\n✔ Peer-Reviewed Publication (Paper ID: 721152)\n   Accepted in Springer LNNS (ADCIS-2026), PAF signed, Alt-Text compliance submitted."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    # Right: Phase 2
    c_p2 = add_card(s3, Inches(6.8), Inches(2.0), card_w, card_h, bg_color=C_BLUE_LIGHT, border_color=C_BLUE)
    tf = c_p2.text_frame
    tf.margin_left = tf.margin_top = Inches(0.35)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PHASE 2 (FINAL DISSERTATION DELIVERABLES)"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "The Production Software & Systems Engineering"
    p.font.name = "Calibri"; p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(12)
    p = tf.add_paragraph()
    p.text = "🚀 Deliverable 1: Live Cloud-Native Web Application\n   Public zero-install URL with live stream visualizer and chaos injection controls.\n\n🚀 Deliverable 2: Native Apache Airflow Provider Plugin\n   Reusable `pip install pipeguard-airflow` package with Medallion DLQ routing.\n\n🚀 Deliverable 3: Autonomous Agent Skill & MCP Server\n   Model Context Protocol (MCP) server for LLM agent self-healing pipeline triage.\n\n🚀 Dynamic Shannon-Entropy Weighting\n   Replaces static weights with data-driven adaptive feature-entropy calibration.\n\n🚀 Closed-Loop Medallion Quarantine & Replay Engine\n   Automates isolation of dirty records in encrypted Parquet DLQ with CLI replay."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    add_notes(s3, "Examiners often ask: 'What did you do in Phase 2 that wasn't already in Phase 1?' This slide provides an unambiguous answer. Phase 1 established the science, proved the metrics, and achieved an accepted Springer LNNS publication. Phase 2 delivers the concrete engineering: the 3 deployment modalities, dynamic entropy calibration, and a closed-loop Medallion DLQ architecture.")

    # =========================================================================
    # SLIDE 4: DELIVERABLE 1 — LIVE CLOUD-NATIVE WEB APPLICATION
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_bg(s4, C_BG_LIGHT)
    add_header(s4, "Deliverable 1 &bull; Public Cloud Showcase", "Live Cloud-Native Web Application & Observability Portal",
               "Publicly accessible zero-install URL enabling examiners and recruiters to test live data streams")

    c_left = add_card(s4, Inches(0.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_WHITE)
    tf = c_left.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PORTAL CAPABILITIES & VALUE"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "Zero-Install Examiner Access"
    p.font.name = "Calibri"; p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Free 24/7 Cloud Hosting:\n  Deployed on Hugging Face Spaces / Render. An examiner opens the URL on their phone, iPad, or laptop—no terminal or Docker needed.\n\n• Interactive Ingestion Simulator:\n  Visualizes sequential streaming microbatches across NYC Taxi, Credit Card, SMD, and Census datasets.\n\n• 'Chaos Monkey' Injection Engine:\n  Allows examiners to click buttons (Null Surge, Covariate Drift, PCA Collapse) and watch PipeGuard respond in real-time.\n\n• Dead-Letter Queue (DLQ) Inspector:\n  Inspects quarantined records with cryptographic SHA-256 audit hashes."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    c_right = add_card(s4, Inches(6.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_WHITE)
    tf = c_right.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "STATUS & SPECIFICATIONS"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_GREEN
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "Technical Architecture & Roadmap"
    p.font.name = "Calibri"; p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "✔ What is Ready Now:\n  • Full HTML5/CSS3 responsive simulation dashboard.\n  • Real-time composite scoring and microbatch navigation.\n  • Python local HTTP runner (verified on port 8000).\n\n🚀 Phase 2 Targets:\n  • Cloud hosting deployment to public domain (e.g. `pipeguard-demo.hf.space`).\n  • Dynamic REST API connection to streaming anomaly engine.\n  • QR Code printed directly on the front cover of the dissertation report."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    add_notes(s4, "Deliverable 1 directly addresses the examiner experience. In many university defenses, laptops run out of battery or port collisions happen. Having a live, publicly hosted web application on Hugging Face Spaces or Render means the external examiner can test PipeGuard directly on their own phone or tablet by scanning a QR code on our thesis cover.")

    # =========================================================================
    # SLIDE 5: DELIVERABLE 2 — NATIVE APACHE AIRFLOW PROVIDER & PLUGIN
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_bg(s5, C_BG_LIGHT)
    add_header(s5, "Deliverable 2 &bull; Data Engineering Core", "Native Apache Airflow Provider & Plugin (`pipeguard-airflow`)",
               "The enterprise industry standard: packaging PipeGuard as an installable drop-in Airflow provider")

    c_left = add_card(s5, Inches(0.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_WHITE)
    tf = c_left.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "HOW DATA ENGINEERS USE IT"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "Drop-In In-DAG Guardrail"
    p.font.name = "Calibri"; p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Standard PyPI Installation:\n  Any data team can install PipeGuard into their Airflow cluster:\n  `pip install apache-airflow-providers-pipeguard`\n\n• Native Custom Operators:\n  `StructuralCheckOperator` (fast schema validation) and `SemanticCheckOperator` (unsupervised ML ensemble).\n\n• Sub-Second In-DAG Latency:\n  Executes in <0.35s per 5,000 rows. Sits between Extract and Transform tasks without breaching batch SLAs.\n\n• Autonomous Medallion Routing:\n  Clean records (S < 0.28) proceed to Silver dbt staging. Anomalies (S >= 0.28) divert to the Dead-Letter Queue (DLQ)."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    # Right: Python code snippet box
    c_right = add_card(s5, Inches(6.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_NAVY_DARK, border_color=RGBColor(30, 41, 59))
    tf = c_right.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PRODUCTION AIRFLOW DAG CODE"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_CYAN
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "# In-DAG Production Quality Gate\nfrom airflow import DAG\nfrom pipeguard.operators import (\n    StructuralCheckOperator,\n    SemanticCheckOperator,\n    MedallionDLQRouteOperator\n)\n\nwith DAG('pipeguard_lake_ingest', ...) as dag:\n    s1 = StructuralCheckOperator(\n        task_id='stage1_schema_gate',\n        dataset_path='s3://lake/bronze/incoming.parquet'\n    )\n    s2 = SemanticCheckOperator(\n        task_id='stage2_ml_gate',\n        if_contamination=0.05,\n        threshold=0.28\n    )\n    # Autonomous Medallion Routing\n    s1 >> s2 >> MedallionDLQRouteOperator()"
    p.font.name = "Consolas"; p.font.size = Pt(9.5); p.font.color.rgb = RGBColor(226, 232, 240)

    add_notes(s5, "Deliverable 2 proves software engineering depth. Great Expectations and Soda are famous because they are Airflow Providers. We are packaging PipeGuard as an official Airflow provider package. A data engineer simply writes 'from pipeguard.operators import SemanticCheckOperator', drops it between extract and transform, and gains automatic ML data quality protection.")

    # =========================================================================
    # SLIDE 6: DELIVERABLE 3 — AUTONOMOUS AGENT SKILL & MCP SERVER
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_bg(s6, C_BG_LIGHT)
    add_header(s6, "Deliverable 3 &bull; 2026 Cutting-Edge Agentic DataOps", "Autonomous Agent Skill & MCP Server (Model Context Protocol)",
               "Empowering LLM agents (Claude / Gemini / Antigravity) to perform self-healing pipeline triage")

    c_left = add_card(s6, Inches(0.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_WHITE)
    tf = c_left.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "AGENTIC CAPABILITIES"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_PURPLE
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "Self-Healing Data Pipelines"
    p.font.name = "Calibri"; p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• The 3:00 AM Alert Problem:\n  When pipelines halt at night due to anomalies, on-call engineers spend hours diagnosing root causes.\n\n• Autonomous Agent Diagnosis:\n  An AI agent connects to PipeGuard via the Model Context Protocol (MCP) tool standard.\n\n• Tool: `pipeguard_inspect_dlq(batch_id)`:\n  The agent reads the quarantine vault, evaluates joint feature drift, and identifies exactly which features triggered the alert.\n\n• Tool: `pipeguard_propose_patch()`:\n  The agent autonomously proposes schema migration patches or triggers a quarantine replay once confirmed."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    # Right: Sample Chat Log
    c_right = add_card(s6, Inches(6.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_PURPLE_LIGHT, border_color=C_PURPLE)
    tf = c_right.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "AUTONOMOUS MCP TRIAGE LOG"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_PURPLE
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "Engineer: \"Why was Batch #25 quarantined this morning?\"\n\nAgent: [Executing MCP Tool: pipeguard.inspect_batch(25)]\n\nAgent Output:\n\"Batch #25 breached the tau = 0.28 threshold with a composite score of 0.364. While individual columns stayed inside historical bounds, PipeGuard's Isolation Forest detected severe joint covariance distortion across PCA features V14 and V17.\n\nDownstream Silver tables were automatically protected. The 412 corrupted records are isolated in encrypted Parquet DLQ with audit hash e3b0c442... Would you like me to generate a schema adjustment patch?\""
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_HEADER

    add_notes(s6, "Deliverable 3 propels PipeGuard into the cutting edge of 2026. By wrapping our detection engine as a Model Context Protocol (MCP) server, an AI agent can autonomously investigate alerts, explain the mathematical reason for quarantine, and assist in self-healing data pipelines. This is a massive differentiator from standard academic projects.")

    # =========================================================================
    # SLIDE 7: ALGORITHMIC ADVANCEMENT — DYNAMIC SHANNON-ENTROPY REWEIGHTING
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_bg(s7, C_BG_LIGHT)
    add_header(s7, "Theoretical Depth", "Algorithmic Advancement: Dynamic Shannon-Entropy Calibration",
               "Answering the examiner's core question: 'Why static weights in Phase 1?'")

    c_left = add_card(s7, Inches(0.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_WHITE)
    tf = c_left.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PHASE 1 BASELINE (STATIC WEIGHTS)"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_AMBER
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "Fixed Empirical Formulation"
    p.font.name = "Calibri"; p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Phase 1 Composite Equation:\n  S_composite = 0.35 S_struct + 0.35 S_IF + 0.20 S_PSI + 0.10 S_ADWIN\n\n• Limitation in Real Production:\n  Fixed weights treat all data regimes identically. If null rates surge heavily, structural checks should dominate. If schema is clean but numerical features drift, ML spatial weights should dynamically increase.\n\n• Calibrated Threshold:\n  Fixed threshold tau = 0.28 established through grid search."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    c_right = add_card(s7, Inches(6.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_GREEN_LIGHT, border_color=C_GREEN)
    tf = c_right.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PHASE 2 ADVANCEMENT (DYNAMIC WEIGHTS)"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_GREEN
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "Information-Entropy Reweighting Engine"
    p.font.name = "Calibri"; p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Dynamic Entropy Calculation H(X_k):\n  Computes Shannon Information Entropy and rolling feature variance on each microbatch.\n\n• Data-Driven Adaptive Weights:\n  w_k = (1 - e_k) / sum(1 - e_j). Detectors displaying high information divergence automatically receive higher voting weights.\n\n• Self-Calibrating Threshold tau(t):\n  Uses rolling Peak-Over-Threshold (Extreme Value Theory) to float tau dynamically with ambient stream noise.\n\n• Research Chapter 5:\n  Provides 15+ pages of sensitivity comparison curves in the thesis."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    add_notes(s7, "Examiners will always ask why we used static 0.35/0.35 weights. In Phase 2, we implement Shannon-Entropy dynamic reweighting. Instead of static weights, the framework evaluates the information entropy of each microbatch and scales the weights dynamically. This gives us strong theoretical novelty for Chapter 5 of the dissertation.")

    # =========================================================================
    # SLIDE 8: CLOSED-LOOP MEDALLION DLQ & REPLAY ARCHITECTURE
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_bg(s8, C_BG_LIGHT)
    add_header(s8, "System Architecture", "Closed-Loop Medallion Architecture & Quarantine Vault",
               "Ensuring end-to-end data integrity from raw bronze landing to silver curation and DLQ replay")

    # 4 Flow Boxes
    box_w = Inches(2.78)
    box_h = Inches(4.8)

    # 1. Bronze
    b1 = add_card(s8, Inches(0.8), Inches(2.0), box_w, box_h, bg_color=C_WHITE)
    tf = b1.text_frame
    tf.margin_left = tf.margin_top = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "1. BRONZE LAYER"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_SLATE_MUTED
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Raw Ingestion"
    p.font.name = "Calibri"; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Streaming landing zone\n• Ingests NYC Taxi, SMD telemetry, or Credit Card streams.\n• Microbatches arrive in 5K-10K row intervals.\n• Unchecked raw data containing potential schema and covariance anomalies."
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.color.rgb = C_SLATE_BODY

    # 2. In-DAG Gate
    b2 = add_card(s8, Inches(3.78), Inches(2.0), box_w, box_h, bg_color=C_BLUE_LIGHT, border_color=C_BLUE)
    tf = b2.text_frame
    tf.margin_left = tf.margin_top = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "2. PIPEGUARD GATE"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Dual-Stage ML Gate"
    p.font.name = "Calibri"; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Stage 1 Structural Check:\n  Validates schema, null-rates, types in linear O(N) time.\n• Stage 2 Semantic ML:\n  Runs Isolation Forest, KS-PSI, and ADWIN in parallel.\n• Computes Composite Score S.\n• Threshold decision at tau = 0.28."
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.color.rgb = C_SLATE_BODY

    # 3. Silver
    b3 = add_card(s8, Inches(6.76), Inches(2.0), box_w, box_h, bg_color=C_GREEN_LIGHT, border_color=C_GREEN)
    tf = b3.text_frame
    tf.margin_left = tf.margin_top = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "3. SILVER TABLE"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_GREEN
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Curated Storage"
    p.font.name = "Calibri"; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Clean Records (S < 0.28)\n• Promoted immediately to PostgreSQL silver schema.\n• Cleared for downstream dbt transformation models.\n• Zero pipeline delay for clean production batches."
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.color.rgb = C_SLATE_BODY

    # 4. DLQ Vault
    b4 = add_card(s8, Inches(9.74), Inches(2.0), box_w, box_h, bg_color=C_RED_LIGHT, border_color=C_RED)
    tf = b4.text_frame
    tf.margin_left = tf.margin_top = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "4. DLQ & REPLAY"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_RED
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Quarantine Vault"
    p.font.name = "Calibri"; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Corrupted (S >= 0.28)\n• Diverted into encrypted Parquet Dead-Letter Queue.\n• Logged with SHA-256 tamper-evident metadata hash.\n• CLI Replay Tool:\n  `pipeguard dlq replay --batch-id X` re-validates after remediation."
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.color.rgb = C_SLATE_BODY

    add_notes(s8, "This architecture proves software engineering maturity. Instead of just printing an error, PipeGuard routes data according to Medallion architecture. Clean batches enter Silver tables, while bad batches are diverted into an encrypted Parquet Dead-Letter Queue with tamper-evident SHA-256 logs and an automated CLI replay mechanism.")

    # =========================================================================
    # SLIDE 9: REPRODUCIBILITY & ZERO-FRICTION ONE-COMMAND DEMO
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_bg(s9, C_BG_LIGHT)
    add_header(s9, "Defense Reproducibility", "The One-Command Demo (`make demo`): 100% Guaranteed Execution",
               "Zero-install, offline-capable local Docker environment eliminating all viva demonstration risks")

    c_left = add_card(s9, Inches(0.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_WHITE)
    tf = c_left.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "WHY EXAMINERS VALUE REPRODUCIBILITY"
    p.font.name = "Calibri"; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)
    p = tf.add_paragraph()
    p.text = "Eliminating the 'Works on My Machine' Trap"
    p.font.name = "Calibri"; p.font.size = Pt(15); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Zero Cloud Credential Hassle:\n  100% self-contained. Runs locally on Docker Compose without requiring live AWS/GCP connectivity in the seminar hall.\n\n• Lightweight Laptop Footprint:\n  Pre-tuned memory limits: total memory consumption is under 2.5 GB RAM, easily running alongside presentation slides.\n\n• Turnkey Orchestration:\n  PostgreSQL (pre-migrated with Medallion schemas), Apache Airflow 2.9 (pre-loaded DAGs), and Grafana (pre-configured drift dashboards)."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    # Right: Terminal launcher card
    c_right = add_card(s9, Inches(6.8), Inches(2.0), Inches(5.72), Inches(4.8), bg_color=C_NAVY_DARK, border_color=RGBColor(30, 41, 59))
    tf = c_right.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ONE-COMMAND LAUNCH SCRIPT"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_CYAN
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "# Single Terminal Command Launches Entire Stack\n$ make demo\n\n[INFO] Starting PostgreSQL 15 Database...\n[INFO] Running Medallion Migrations (bronze/silver/dlq)...\n[INFO] Initializing Apache Airflow 2.9 LocalExecutor...\n[INFO] Registering PipeGuard Custom Operators...\n[INFO] Starting Local Observability Portal...\n\n======================================================\n✔ PIPEGUARD PLATFORM ONLINE:\n  • Web Dashboard:  http://localhost:8000\n  • Airflow DAGs:   http://localhost:8080\n  • Grafana Drift:  http://localhost:3000\n======================================================"
    p.font.name = "Consolas"; p.font.size = Pt(9.5); p.font.color.rgb = RGBColor(226, 232, 240)

    add_notes(s9, "A common pitfall in final year defenses is a broken live demo due to WiFi drops or environment mismatches. Our 'make demo' script packages the entire stack into a turnkey Docker Compose runner that launches in 30 seconds completely offline.")

    # =========================================================================
    # SLIDE 10: 10-WEEK IMPLEMENTATION ROADMAP & MILESTONES
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_bg(s10, C_BG_LIGHT)
    add_header(s10, "Timeline & Execution", "Phase 2 Implementation Roadmap: 4 Structured Sprints",
               "A disciplined 10-week sprint plan ensuring on-time dissertation completion and defense readiness")

    sprint_w = Inches(2.78)
    sprint_h = Inches(4.8)

    # Sprint 1
    s_c1 = add_card(s10, Inches(0.8), Inches(2.0), sprint_w, sprint_h, bg_color=C_WHITE, border_color=C_BLUE)
    tf = s_c1.text_frame
    tf.margin_left = tf.margin_top = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SPRINT 01 (WEEKS 1-2)"
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Packaging & Entropy Engine"
    p.font.name = "Calibri"; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Package core engine into standalone `pipeguard` library (`pyproject.toml`).\n\n• Implement Shannon Entropy dynamic reweighting module.\n\n• Automated threshold calibration (Peak-Over-Threshold / EVT).\n\n• Deliverable: Standalone CLI tool (`pipeguard scan`)."
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.color.rgb = C_SLATE_BODY

    # Sprint 2
    s_c2 = add_card(s10, Inches(3.78), Inches(2.0), sprint_w, sprint_h, bg_color=C_WHITE, border_color=C_BLUE)
    tf = s_c2.text_frame
    tf.margin_left = tf.margin_top = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SPRINT 02 (WEEKS 3-4)"
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Airflow Provider & DLQ"
    p.font.name = "Calibri"; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Build native `apache-airflow-providers-pipeguard` plugin.\n\n• Implement Medallion Parquet Dead-Letter Queue persistence.\n\n• Build quarantine replay CLI (`pipeguard dlq replay`).\n\n• Deliverable: Working Airflow provider with automated DLQ routing."
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.color.rgb = C_SLATE_BODY

    # Sprint 3
    s_c3 = add_card(s10, Inches(6.76), Inches(2.0), sprint_w, sprint_h, bg_color=C_WHITE, border_color=C_BLUE)
    tf = s_c3.text_frame
    tf.margin_left = tf.margin_top = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SPRINT 03 (WEEKS 5-6)"
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Agent Skill & MCP Server"
    p.font.name = "Calibri"; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Implement Model Context Protocol (MCP) server endpoints.\n\n• Define tools: `inspect_batch` and `propose_schema_patch`.\n\n• Build end-to-end autonomous agent triage test suite.\n\n• Deliverable: Functional MCP server for AI-driven DataOps."
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.color.rgb = C_SLATE_BODY

    # Sprint 4
    s_c4 = add_card(s10, Inches(9.74), Inches(2.0), sprint_w, sprint_h, bg_color=C_WHITE, border_color=C_BLUE)
    tf = s_c4.text_frame
    tf.margin_left = tf.margin_top = Inches(0.25)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SPRINT 04 (WEEKS 7-10)"
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_BLUE
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Deploy & Final Thesis"
    p.font.name = "Calibri"; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Deploy public cloud web application (Hugging Face / Render).\n\n• Execute memory, CPU, and latency scaling profiling.\n\n• Author final dissertation report chapters (Chapters 4-7).\n\n• Deliverable: Final thesis dossier & defense slide deck."
    p.font.name = "Calibri"; p.font.size = Pt(9.5); p.font.color.rgb = C_SLATE_BODY

    add_notes(s10, "This 10-week sprint plan ensures steady, measurable progression. In Weeks 1-2 we package the core engine with dynamic entropy. In Weeks 3-4 we finalize the Airflow Provider and DLQ. In Weeks 5-6 we add the MCP Agent Skill, and in Weeks 7-10 we complete cloud deployment, profiling, and final dissertation writing.")

    # =========================================================================
    # SLIDE 11: ACADEMIC RIGOR & THE "1/4TH OF A PH.D." STANDARD
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_bg(s11, C_BG_LIGHT)
    add_header(s11, "Evaluation Bar", "Academic Rigor: Fulfilling the '1/4th of a Ph.D.' Standard",
               "How PipeGuard's multi-tier deliverable clearly separates itself from standard master's coursework")

    col_w3 = Inches(3.78)
    col_h3 = Inches(4.8)

    # 1. B.Tech
    c_btech = add_card(s11, Inches(0.8), Inches(2.0), col_w3, col_h3, bg_color=C_WHITE)
    tf = c_btech.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "TYPICAL B.TECH PROJECT"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_SLATE_MUTED
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Toy Script Quality"
    p.font.name = "Calibri"; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Standalone Python / Jupyter notebook.\n\n• Runs offline on toy CSV datasets.\n\n• Static accuracy metrics printed to terminal.\n\n• Zero pipeline orchestration, zero containerization.\n\n• Fails immediately if new records arrive.\n\n• No peer-reviewed publication."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    # 2. Standard M.Tech
    c_mtech = add_card(s11, Inches(4.78), Inches(2.0), col_w3, col_h3, bg_color=C_WHITE)
    tf = c_mtech.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "STANDARD M.TECH BASELINE"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_AMBER
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Partial Prototype"
    p.font.name = "Calibri"; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "• Basic Airflow DAG running on local machine.\n\n• Single algorithm (e.g. basic Isolation Forest).\n\n• Simple database logging without quarantine.\n\n• Unvalidated weights and thresholds.\n\n• Difficult for external examiners to reproduce.\n\n• Often lacks top-tier Scopus/LNNS indexing."
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_BODY

    # 3. PipeGuard Deliverable
    c_pg = add_card(s11, Inches(8.76), Inches(2.0), col_w3, col_h3, bg_color=C_GREEN_LIGHT, border_color=C_GREEN)
    tf = c_pg.text_frame
    tf.margin_left = tf.margin_top = Inches(0.3)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "PIPEGUARD DISSERTATION"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_GREEN
    p.space_after = Pt(4)
    p = tf.add_paragraph()
    p.text = "Enterprise Data Platform"
    p.font.name = "Calibri"; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = C_SLATE_HEADER
    p.space_after = Pt(8)
    p = tf.add_paragraph()
    p.text = "✔ Accepted Springer LNNS Paper (ADCIS-2026)\n\n✔ Live Web App: Public URL on cloud\n\n✔ Airflow Provider: Official drop-in plugin\n\n✔ Agent Skill: Autonomous MCP triage tool\n\n✔ Closed-Loop Medallion DLQ Vault + Replay\n\n✔ Dynamic Entropy-Adaptive Weight Calibration\n\n✔ 1-Command Reproducibility (`make demo`)"
    p.font.name = "Calibri"; p.font.size = Pt(10); p.font.color.rgb = C_SLATE_HEADER

    add_notes(s11, "University panels expect an M.Tech project to approach 1/4th of a PhD thesis. PipeGuard achieves this standard by delivering peer-reviewed science published in Springer Nature LNNS, alongside a production-ready Airflow provider, a live public cloud portal, and an autonomous AI agent skill.")

    # =========================================================================
    # SLIDE 12: CONCLUSION & SUPERVISOR GUIDANCE / Q&A
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_bg(s12, C_NAVY_DARK)

    # University Bar
    pill = add_card(s12, Inches(0.8), Inches(0.6), Inches(11.733), Inches(0.44), bg_color=RGBColor(30, 41, 59), border_color=RGBColor(51, 65, 85))
    ptf = pill.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pp.text = "PHASE 2 ROADMAP APPROVAL & SUPERVISOR ALIGNMENT"
    pp.font.name = "Calibri"; p.font.size = Pt(10); pp.font.bold = True; pp.font.color.rgb = C_CYAN

    # Conclusion Card
    box_c = add_card(s12, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.4), bg_color=C_NAVY_SURFACE, border_color=RGBColor(30, 41, 59))
    tf = box_c.text_frame
    tf.margin_left = tf.margin_top = Inches(0.4)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Executive Summary & Next Actions"
    p.font.name = "Calibri"; p.font.size = Pt(20); p.font.bold = True; p.font.color.rgb = C_WHITE
    p.space_after = Pt(10)
    p = tf.add_paragraph()
    p.text = "1. Research Foundation is Fully Secured:\n   Our peer-reviewed conference paper is accepted and presented at ADCIS-2026 for Springer Nature LNNS (Paper ID: 721152), with the Publishing Agreement signed and Alt-Text submitted.\n\n2. Concrete Engineering Deliverables Established:\n   Phase 2 does not reinvent the wheel. We are packaging our verified algorithms into three industry-standard formats: a Live Cloud Web App, an Apache Airflow Provider Plugin, and an Autonomous Agent Skill (MCP).\n\n3. High-Value Academic & Career Positioning:\n   This portfolio directly positions the thesis as a production DataOps platform, exceeding the university's 1/4th PhD quality bar and creating top-tier Senior Data Engineering / MLOps industry readiness.\n\nRequest for Guidance & Approval:\nI respectfully request the committee's approval on this Phase 2 roadmap to commence Sprint 01."
    p.font.name = "Calibri"; p.font.size = Pt(11.5); p.font.color.rgb = RGBColor(226, 232, 240)
    p.space_after = Pt(16)

    p_sign = tf.add_paragraph()
    p_sign.text = "Renold Stephen R ([student ID])  |  M.Tech CSE  |  Supervisors: Dr. H. Karthikeyan & Dr. Diana Jeba Jingle I"
    p_sign.font.name = "Calibri"; p_sign.font.size = Pt(11); p_sign.font.bold = True; p_sign.font.color.rgb = C_CYAN

    add_notes(s12, "To conclude, Phase 1 research is fully secured with our Springer LNNS publication. Phase 2 gives our project the concrete software engineering artifacts—the Live Web App, the Airflow Plugin, and the Agent Skill—that make it an unforgettable, top-scoring M.Tech dissertation. Thank you, professors, and I look forward to your guidance and feedback.")

    # Save presentation
    output_path = "research/ppt/PipeGuard_Phase2_Deliverables_Pitch.preview.pptx"
    prs.save(output_path)
    print(f"Phase 2 Deliverables Pitch Presentation saved successfully to: {output_path}")

if __name__ == '__main__':
    build_presentation()
