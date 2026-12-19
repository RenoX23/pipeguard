import os
import sys
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def build_phase1_major_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # University & Enterprise Palette
    C_NAVY_DARK = RGBColor(10, 15, 29)      # #0A0F1D (Hero dark)
    C_NAVY_SURFACE = RGBColor(15, 23, 42)   # #0F172A
    C_SLATE_HEADER = RGBColor(15, 23, 42)   # #0F172A (Header / titles)
    C_SLATE_BODY = RGBColor(51, 65, 85)     # #334155 (Main text)
    C_SLATE_MUTED = RGBColor(100, 116, 139) # #64748B (Subtitles)
    C_BLUE = RGBColor(37, 99, 235)          # #2563EB (Primary blue)
    C_BLUE_LIGHT = RGBColor(239, 246, 255)  # #EFF6FF (Card bg light)
    C_GREEN = RGBColor(16, 185, 129)        # #10B981 (Success green)
    C_GREEN_LIGHT = RGBColor(236, 253, 245) # #ECFDF5
    C_RED = RGBColor(239, 68, 68)           # #EF4444 (Alert red)
    C_RED_LIGHT = RGBColor(254, 242, 242)   # #FEF2F2
    C_AMBER = RGBColor(245, 158, 11)        # #F59E0B (Warning)
    C_AMBER_LIGHT = RGBColor(255, 251, 235) # #FFFBEB
    C_BORDER = RGBColor(226, 232, 240)      # #E2E8F0
    C_WHITE = RGBColor(255, 255, 255)
    C_BG_LIGHT = RGBColor(248, 250, 252)    # #F8FAFC
    C_CYAN = RGBColor(56, 189, 248)         # #38BDF8
    C_GOLD = RGBColor(234, 179, 8)          # #EAB308

    def add_bg(slide, color):
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.color.rgb = color
        return shape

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

        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.68), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = C_BORDER
        line.line.color.rgb = C_BORDER

    def add_card(slide, left, top, width, height, bg_color=C_WHITE, border_color=C_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    def add_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (Academic Prestige Navy)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    add_bg(s1, C_NAVY_DARK)

    # University Tag Pill
    pill = add_card(s1, Inches(0.8), Inches(0.6), Inches(11.733), Inches(0.44), bg_color=RGBColor(30, 41, 59), border_color=RGBColor(51, 65, 85))
    ptf = pill.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pp.text = "CHRIST (DEEMED TO BE UNIVERSITY), BANGALORE | DEPT. OF COMPUTER SCIENCE & ENGINEERING | MTCS382"
    pp.font.name = "Calibri"
    pp.font.size = Pt(10)
    pp.font.bold = True
    pp.font.color.rgb = C_CYAN

    # Main Dissertation Title
    tb_title = s1.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.733), Inches(2.2))
    ttf = tb_title.text_frame
    ttf.word_wrap = True
    tp = ttf.paragraphs[0]
    tp.text = "Automated Detection and Quarantine of Data Quality Anomalies in Cloud-Native ETL Pipelines Using Unsupervised Machine Learning"
    tp.font.name = "Calibri"
    tp.font.size = Pt(25)
    tp.font.bold = True
    tp.font.color.rgb = C_WHITE
    tp.space_after = Pt(6)

    tp_sub = ttf.add_paragraph()
    tp_sub.text = "M.Tech Dissertation Phase – 1 Major Viva-Voce Examination | Framework Code: PipeGuard"
    tp_sub.font.name = "Calibri"
    tp_sub.font.size = Pt(14)
    tp_sub.font.color.rgb = C_CYAN

    # Candidate & Supervisor Card
    info_card = add_card(s1, Inches(0.8), Inches(3.8), Inches(11.733), Inches(3.1), bg_color=C_NAVY_SURFACE, border_color=RGBColor(30, 41, 59))
    itf = info_card.text_frame
    itf.margin_left = Inches(0.4)
    itf.margin_top = Inches(0.3)
    itf.word_wrap = True

    ip1 = itf.paragraphs[0]
    ip1.text = "Candidate Details:"
    ip1.font.name = "Calibri"
    ip1.font.size = Pt(13)
    ip1.font.bold = True
    ip1.font.color.rgb = C_GOLD
    ip1.space_after = Pt(2)

    ip2 = itf.add_paragraph()
    ip2.text = "RENOLD STEPHEN R  |  Register No: [student ID]  |  Class: 3MTCS  |  M.Tech in Computer Science & Engineering"
    ip2.font.name = "Calibri"
    ip2.font.size = Pt(13)
    ip2.font.bold = True
    ip2.font.color.rgb = C_WHITE
    ip2.space_after = Pt(12)

    ip3 = itf.add_paragraph()
    ip3.text = "Research Guidance:"
    ip3.font.name = "Calibri"
    ip3.font.size = Pt(13)
    ip3.font.bold = True
    ip3.font.color.rgb = C_GOLD
    ip3.space_after = Pt(2)

    ip4 = itf.add_paragraph()
    ip4.text = "• Internal Guide: Dr. Karthikeyan H, Assistant Professor, Dept. of CSE, CHRIST (Deemed to be University)\n• Research Supervisor: Dr. Diana Jeba Jingle I, Associate Professor & Research Supervisor"
    ip4.font.name = "Calibri"
    ip4.font.size = Pt(12)
    ip4.font.color.rgb = RGBColor(226, 232, 240)
    ip4.space_after = Pt(12)

    ip5 = itf.add_paragraph()
    ip5.text = "Academic Milestone: Research Paper Accepted & Presented at ADCIS-2026 International Conference (Certificate Awarded)"
    ip5.font.name = "Calibri"
    ip5.font.size = Pt(11)
    ip5.font.bold = True
    ip5.font.color.rgb = C_GREEN

    add_notes(s1, "Respected External Examiner, Dr. Karthikeyan, Dr. Diana, and faculty members: Good morning. I am Renold Stephen R, Register Number [student ID], presenting my M.Tech Dissertation Phase-1 Major Viva-Voce on 'Automated Detection and Quarantine of Data Quality Anomalies in Cloud-Native ETL Pipelines Using Unsupervised Machine Learning'—codenamed PipeGuard. I am also honored to share that the core architecture and empirical results of this work were peer-reviewed, accepted, and presented at the ADCIS-2026 International Conference.")

    # =========================================================================
    # SLIDE 2: EXTERNAL VALIDATION — ADCIS-2026 CONFERENCE PRESENTATION
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_bg(s2, C_BG_LIGHT)
    add_header(s2, "Academic Peer Review & External Validation", "ADCIS-2026 International Conference Presentation", "Peer-reviewed acceptance and oral presentation prior to Phase-1 major examination")

    # Left Highlight Box
    c_conf_left = add_card(s2, Inches(0.8), Inches(1.9), Inches(5.7), Inches(5.0), bg_color=C_BLUE_LIGHT, border_color=C_BLUE)
    ctf = c_conf_left.text_frame
    ctf.margin_left = ctf.margin_top = ctf.margin_right = Inches(0.3)
    ctf.word_wrap = True

    cp1 = ctf.paragraphs[0]
    cp1.text = "CONFERENCE DETAILS & ACCEPTANCE"
    cp1.font.name = "Calibri"
    cp1.font.size = Pt(12)
    cp1.font.bold = True
    cp1.font.color.rgb = C_BLUE
    cp1.space_after = Pt(8)

    cp2 = ctf.add_paragraph()
    cp2.text = "• Venue: 3rd International Conference on Advances in Data-Driven Computing and Intelligent Systems (ADCIS-2026)\n• Mode: Oral Technical Session Presentation (Virtual)\n• Presenter: Renold Stephen R (Reg No: [student ID])\n• Official Status: Certificate of Presentation Awarded\n• Research Paper Title: 'Automated Detection and Quarantine of Data Quality Anomalies in Cloud-Native ETL Pipelines Using Unsupervised Machine Learning'\n• Reviewer Verdict: Rigorous mathematical foundation, novel dual-stage in-DAG architecture, and reproducible benchmark validation across real-world datasets."
    cp2.font.name = "Calibri"
    cp2.font.size = Pt(11.5)
    cp2.font.color.rgb = C_SLATE_BODY

    # Right Box: Value for Phase-1 Viva
    c_conf_right = add_card(s2, Inches(6.8), Inches(1.9), Inches(5.7), Inches(5.0), bg_color=C_WHITE, border_color=C_BORDER)
    crtf = c_conf_right.text_frame
    crtf.margin_left = crtf.margin_top = crtf.margin_right = Inches(0.3)
    crtf.word_wrap = True

    crp1 = crtf.paragraphs[0]
    crp1.text = "ACADEMIC IMPACT & METHODOLOGICAL RIGOR"
    crp1.font.name = "Calibri"
    crp1.font.size = Pt(12)
    crp1.font.bold = True
    crp1.font.color.rgb = C_GREEN
    crp1.space_after = Pt(8)

    crp2 = crtf.add_paragraph()
    crp2.text = "Key Contributions Validated by International Reviewers:\n\n1. Autonomous Dynamic Schema Inference:\n   Replacing brittle static rules with adaptive Gaussian null calibration (μ + 2σ).\n\n2. Dual-Stage In-DAG ML Ensemble:\n   Coupling lightweight Stage-1 filtering with Stage-2 Isolation Forest, Population Stability Index (PSI), and ADWIN drift tracking.\n\n3. Empirical Baseline Killshot against Great Expectations:\n   Achieving 88.4%–93.0% fraud detection where Great Expectations failed completely (0.00% DR) due to univariate limitations.\n\n4. Zero-Downtime Dead Letter Queue (DLQ):\n   Calibrated 3-tier risk routing preventing downstream data warehouse poisoning."
    crp2.font.name = "Calibri"
    crp2.font.size = Pt(11)
    crp2.font.color.rgb = C_SLATE_BODY

    add_notes(s2, "To establish our methodological credibility: Before appearing for this major viva today, our research underwent blind peer review and was accepted at ADCIS-2026. The presentation has concluded and the official Certificate of Presentation has been awarded. The international review committee specifically commended the empirical comparison against Great Expectations and our zero-downtime DLQ architecture.")

    # =========================================================================
    # SLIDE 3: EXECUTIVE MOTIVATION & PROBLEM CONTEXT
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_bg(s3, C_BG_LIGHT)
    add_header(s3, "Industrial Motivation", "The Silent Crisis in Modern Cloud ETL Pipelines", "Why existing rule-based validation frameworks fail in production")

    # 3 Column Cards
    col_w = Inches(3.7)
    gap = Inches(0.3)

    # Card 1: Cloud Scale
    c1 = add_card(s3, Inches(0.8), Inches(1.9), col_w, Inches(5.0))
    t1 = c1.text_frame
    t1.margin_left = t1.margin_top = t1.margin_right = Inches(0.3)
    t1.word_wrap = True
    p = t1.paragraphs[0]
    p.text = "01 | Scale & Speed"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)
    p = t1.add_paragraph()
    p.text = "Modern pipelines process millions of events daily across microservices.\n\n• ETL orchestrators (Apache Airflow, dbt) lack in-flight ML inspection.\n• High-velocity batches ingest unverified payloads straight into bronze and silver data lakes.\n• Over 80% of data engineering time is consumed by debugging corrupt ingestion runs."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    # Card 2: Silent Data Corruption
    c2 = add_card(s3, Inches(0.8) + col_w + gap, Inches(1.9), col_w, Inches(5.0), bg_color=C_RED_LIGHT, border_color=C_RED)
    t2 = c2.text_frame
    t2.margin_left = t2.margin_top = t2.margin_right = Inches(0.3)
    t2.word_wrap = True
    p = t2.paragraphs[0]
    p.text = "02 | Silent Data Corruption"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_RED
    p.space_after = Pt(6)
    p = t2.add_paragraph()
    p.text = "Subtle anomalies do not throw syntax exceptions—they poison downstream analytics.\n\n• Multi-attribute shifts: Features stay within univariate min/max bounds, but covariance collapses.\n• Concept drift: Gradual economic or behavioural shifts degrade ML accuracy.\n• Upstream null surges: Intermittent API drops pollute critical reporting models."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    # Card 3: Rule Brittleness
    c3 = add_card(s3, Inches(0.8) + (col_w + gap)*2, Inches(1.9), col_w, Inches(5.0))
    t3 = c3.text_frame
    t3.margin_left = t3.margin_top = t3.margin_right = Inches(0.3)
    t3.word_wrap = True
    p = t3.paragraphs[0]
    p.text = "03 | Rule-Based Failure"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_AMBER
    p.space_after = Pt(6)
    p = t3.add_paragraph()
    p.text = "Great Expectations & dbt tests rely on manual human authoring.\n\n• Manual fatigue: Writing 10 rules per table across 200 tables requires 2,000 brittle rules.\n• Zero learning: Cannot dynamically recalibrate when seasonal data shifts.\n• Binary failure: Halts the entire pipeline for benign warnings or fails silently on complex fraud."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    add_notes(s3, "In modern data-centric AI, data pipelines are the lifeblood of enterprise decision-making. However, modern ETL orchestrators suffer from what literature terms Silent Data Corruption. Syntax errors are easy to catch, but multi-attribute anomalies and subtle drifts evade simple null checks. Tools like Great Expectations require thousands of hand-crafted rules that break whenever underlying distributions naturally evolve.")

    # =========================================================================
    # SLIDE 4: SYSTEMATIC RESEARCH GAP MATRIX
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_bg(s4, C_BG_LIGHT)
    add_header(s4, "Literature Survey & Gap Analysis", "Systematic Research Gap Matrix", "Comparative benchmarking of existing paradigms against PipeGuard")

    gap_card = add_card(s4, Inches(0.8), Inches(1.9), Inches(11.733), Inches(5.0))
    gtf = gap_card.text_frame
    gtf.margin_left = gtf.margin_top = gtf.margin_right = Inches(0.3)
    gtf.word_wrap = True

    # Build formatted table
    tbl_shape = s4.shapes.add_table(5, 6, Inches(1.0), Inches(2.1), Inches(11.333), Inches(4.5))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(2.2)
    tbl.columns[1].width = Inches(1.8)
    tbl.columns[2].width = Inches(1.8)
    tbl.columns[3].width = Inches(1.8)
    tbl.columns[4].width = Inches(1.8)
    tbl.columns[5].width = Inches(1.933)

    headers = ["Dimension / Feature", "Great Expectations", "AWS Deequ", "Monte Carlo / Bigeye", "Narayanan (2024)", "PipeGuard (Ours)"]
    for c_idx, h in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY_DARK if c_idx < 5 else C_BLUE
        cp = cell.text_frame.paragraphs[0]
        cp.text = h
        cp.font.name = "Calibri"
        cp.font.size = Pt(11)
        cp.font.bold = True
        cp.font.color.rgb = C_WHITE
        cp.alignment = PP_ALIGN.CENTER

    matrix_rows = [
        ["Detection Paradigm", "Static Univariate Rules", "Spark Scala Rules", "Proprietary ML / SaaS", "Kafka DLQ Rules", "Dual-Stage Unsupervised ML"],
        ["Authoring Overhead", "High (Manual Rules)", "High (Code DSL)", "Zero (Black Box)", "Moderate (Configs)", "Zero (Auto Schema & ML)"],
        ["Multivariate Sensitivity", "None (0.00% on Fraud)", "None (Univariate)", "Heuristic Metadata", "None (Schema only)", "High (Isolation Forest)"],
        ["Concept Drift Tracking", "None (Static Bounds)", "Batch Metrics only", "Proprietary Time-Series", "None", "Active (PSI + ADWIN)"],
    ]

    for r_idx, row in enumerate(matrix_rows):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_WHITE if c_idx < 5 else C_GREEN_LIGHT
            cp = cell.text_frame.paragraphs[0]
            cp.text = val
            cp.font.name = "Calibri"
            cp.font.size = Pt(10.5)
            if c_idx == 0 or c_idx == 5:
                cp.font.bold = True
            if c_idx == 5:
                cp.font.color.rgb = RGBColor(6, 95, 70)
            else:
                cp.font.color.rgb = C_SLATE_BODY

    add_notes(s4, "Our survey of over 18 seminal papers revealed a clear research gap. Rule-based tools like Great Expectations and Deequ are open-source but require immense authoring effort and are completely blind to multivariate drift. Proprietary tools like Monte Carlo are closed-source and expensive. Closest prior work by Narayanan in 2024 proposed dead-letter streams but lacked an in-DAG dual-stage ML ensemble. PipeGuard bridges this gap completely.")

    # =========================================================================
    # SLIDE 5: FORMAL PROBLEM STATEMENT & MATHEMATICAL FORMULATION
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_bg(s5, C_BG_LIGHT)
    add_header(s5, "Mathematical Problem Formulation", "Formal Definition of In-DAG Anomaly Quarantine", "Rigorous mathematical formulation for unsupervised risk scoring and routing")

    # Math Card Left
    c_m1 = add_card(s5, Inches(0.8), Inches(1.9), Inches(5.7), Inches(5.0))
    mtf1 = c_m1.text_frame
    mtf1.margin_left = mtf1.margin_top = mtf1.margin_right = Inches(0.3)
    mtf1.word_wrap = True

    p = mtf1.paragraphs[0]
    p.text = "1. INGESTION & REFERENCE WINDOW"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)

    p = mtf1.add_paragraph()
    p.text = "Let an ETL pipeline ingest a sequential stream of batches:\n   B = {B_1, B_2, ..., B_t},   where B_t ∈ R^(m × d)\n\n• m: Batch record count\n• d: Heterogeneous feature dimensions\n\nA baseline reference window represents verified operational history:\n   W_ref ∈ R^(n × d)   (where n >> m, n = 10,000 records)"
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY
    p.space_after = Pt(12)

    p = mtf1.add_paragraph()
    p.text = "2. UNSUPERVISED SCORING OBJECTIVE"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)

    p = mtf1.add_paragraph()
    p.text = "Formulate an unsupervised risk scoring function:\n   S(B_t; W_ref) -> [0, 1]\nmapping each batch to a bounded severity score without ground-truth labels during execution."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    # Math Card Right
    c_m2 = add_card(s5, Inches(6.8), Inches(1.9), Inches(5.7), Inches(5.0))
    mtf2 = c_m2.text_frame
    mtf2.margin_left = mtf2.margin_top = mtf2.margin_right = Inches(0.3)
    mtf2.word_wrap = True

    p = mtf2.paragraphs[0]
    p.text = "3. THREE-TIERED QUARANTINE ROUTING"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_GREEN
    p.space_after = Pt(6)

    p = mtf2.add_paragraph()
    p.text = "Define a dynamic partition routing function Q(B_t, S(B_t)):\n\nQ(B_t) = \n• T_silver        if  S(B_t) < τ_review        [Clean Records]\n• T_review      if  τ_review ≤ S(B_t) < τ_high [DLQ Slack Review]\n• T_highrisk    if  S(B_t) ≥ τ_high         [DLQ Incident Halting]\n\nCalibrated Thresholds:\n• τ_review = 0.40  (Provisional warning threshold)\n• τ_high   = 0.70  (Critical contamination quarantine)\n• Operational Decision Boundary: τ_crit = 0.28"
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    add_notes(s5, "Here is our formal problem statement as defined in Chapter 3 of the dissertation report. We represent the pipeline as an ordered sequence of batches B_t in R^(m x d). Our goal is to compute an unsupervised mapping S(B_t) in [0, 1] against reference window W_ref. Instead of binary pipeline failure, we define partition routing Q(B_t) that splits data across clean silver tables, non-blocking review queues, and high-risk DLQ tables.")

    # =========================================================================
    # SLIDE 6: RESEARCH OBJECTIVES & PHASE-1 MAPPING
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_bg(s6, C_BG_LIGHT)
    add_header(s6, "Research Scope & Alignment", "Dissertation Objectives & Phase-1 Milestone Completion", "Mapping of Phase-1 deliverables to stated research objectives")

    objs = [
        ("Objective 1: Foundation & Gap Analysis", "Characterize empirical limitations of rule-based and ML systems; establish formal research gap.", "100% Completed", "18+ Papers Surveyed, Systematic Gap Matrix formulated in Chapter 2."),
        ("Objective 2: Framework Design & Operators", "Design PipeGuard as native Apache Airflow operators with zero-config dynamic schema inference.", "100% Completed", "StructuralCheckOperator & SemanticCheckOperator implemented natively in Airflow 2.9."),
        ("Objective 3: Scoring & Quarantine Integration", "Develop composite scoring synthesizing heterogeneous detectors into 3-tier DLQ routing.", "100% Completed", "Calibrated 4-component composite score; automated dbt materialization into Silver/DLQ."),
        ("Objective 4: Empirical Benchmarking & Validation", "Evaluate PipeGuard against Great Expectations on 4 benchmark datasets across 60 ablation runs.", "100% Completed", "Evaluated on 4.08M records; 100% batch quarantine; paper accepted at ADCIS-2026.")
    ]

    card_y = Inches(1.9)
    for title, desc, status, deliverable in objs:
        c_obj = add_card(s6, Inches(0.8), card_y, Inches(11.733), Inches(1.15))
        otf = c_obj.text_frame
        otf.margin_left = Inches(0.3)
        otf.margin_top = Inches(0.18)
        otf.word_wrap = True

        p = otf.paragraphs[0]
        p.text = f"{title}  —  "
        p.font.name = "Calibri"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = C_BLUE

        r_stat = p.add_run()
        r_stat.text = status
        r_stat.font.bold = True
        r_stat.font.color.rgb = C_GREEN

        p_sub = otf.add_paragraph()
        p_sub.text = f"Goal: {desc}\nOutcome: {deliverable}"
        p_sub.font.name = "Calibri"
        p_sub.font.size = Pt(10.5)
        p_sub.font.color.rgb = C_SLATE_BODY

        card_y += Inches(1.28)

    add_notes(s6, "In Phase 1, we set four rigorous research objectives. I am pleased to report that all four objectives have been 100% fulfilled. Objective 1 established the gap; Objective 2 produced custom Airflow operators; Objective 3 integrated our composite scoring and DLQ routing; and Objective 4 validated our work across 4 datasets and 60 ablation runs.")

    # =========================================================================
    # SLIDE 7: SYSTEM ARCHITECTURE (FIGURE 4.1)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_bg(s7, C_BG_LIGHT)
    add_header(s7, "End-to-End System Design", "PipeGuard Cloud-Native System Architecture", "Dual-stage in-DAG quality gatekeeper embedded between ingestion and warehouse")

    # Left: Embed Architecture Diagram
    img_path_f1 = "research/paper/figures/F1_architecture_fix.png"
    if os.path.exists(img_path_f1):
        s7.shapes.add_picture(img_path_f1, Inches(0.8), Inches(1.9), width=Inches(6.8))

    # Right: Technical Description
    c_arch_desc = add_card(s7, Inches(7.8), Inches(1.9), Inches(4.733), Inches(5.0))
    atf = c_arch_desc.text_frame
    atf.margin_left = atf.margin_top = atf.margin_right = Inches(0.3)
    atf.word_wrap = True

    p = atf.paragraphs[0]
    p.text = "CORE ARCHITECTURAL HIGHLIGHTS"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p.space_after = Pt(8)

    p = atf.add_paragraph()
    p.text = "1. In-DAG In-Flight Execution:\n   Embedded directly between raw ingestion and dbt silver staging—not an external post-hoc dashboard.\n\n2. XCom Telemetry Bus:\n   Stage 1 passes lightweight structural metrics to Stage 2 via Airflow XCom metadata bus.\n\n3. Parallel ML Execution:\n   Isolation Forest, PSI, and ADWIN execute concurrently in Stage 2 workers.\n\n4. Zero-Halt DLQ Routing:\n   Clean data flows to silver warehouse; suspicious data is diverted to dlq.review without breaking DAG dependencies."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    add_notes(s7, "Figure 4.1 illustrates our end-to-end cloud-native architecture. Incoming batches enter the DAG and immediately undergo Stage 1 structural inspection. The computed structural score is passed via Airflow XCom to Stage 2, which runs Isolation Forest, PSI, and ADWIN. The composite score dictates downstream dbt materialization into either clean silver tables or quarantined DLQ models.")

    # =========================================================================
    # SLIDE 8: MATHEMATICAL METHODOLOGY — STAGE 1 & STAGE 2
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_bg(s8, C_BG_LIGHT)
    add_header(s8, "Mathematical Methodology", "Multi-Stage Anomaly Detection Algorithms", "Mathematical formulations powering Stage 1 heuristics and Stage 2 ML ensemble")

    # 4 Algorithmic Quadrants
    w_q = Inches(5.7)
    h_q = Inches(2.4)

    # Q1: Stage 1 Nulls
    c_q1 = add_card(s8, Inches(0.8), Inches(1.9), w_q, h_q)
    q1 = c_q1.text_frame
    q1.margin_left = q1.margin_top = q1.margin_right = Inches(0.25)
    q1.word_wrap = True
    p = q1.paragraphs[0]
    p.text = "Stage 1: Dynamic Null Thresholding"
    p.font.name = "Calibri"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p = q1.add_paragraph()
    p.text = "θ_null(j) = μ_null(j) + 2·σ_null(j)\n\nS_struct = 0.60·P_null + 0.30·P_schema + 0.10·P_format\n• Automatically adapts bounds from historical window W_ref.\n• Ultra-fast rejection (<2ms) of structural corruption."
    p.font.name = "Calibri"
    p.font.size = Pt(10)
    p.font.color.rgb = C_SLATE_BODY

    # Q2: Isolation Forest
    c_q2 = add_card(s8, Inches(6.8), Inches(1.9), w_q, h_q)
    q2 = c_q2.text_frame
    q2.margin_left = q2.margin_top = q2.margin_right = Inches(0.25)
    q2.word_wrap = True
    p = q2.paragraphs[0]
    p.text = "Stage 2: Isolation Forest (Multivariate Outliers)"
    p.font.name = "Calibri"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p = q2.add_paragraph()
    p.text = "s(x, n) = 2^(-E(h(x)) / c(n))\nc(n) = 2(ln(n-1) + 0.5772) - 2(n-1)/n\n• Detects multivariate anomalies via binary partitioning.\n• Shorter average tree path length h(x) signifies anomalies."
    p.font.name = "Calibri"
    p.font.size = Pt(10)
    p.font.color.rgb = C_SLATE_BODY

    # Q3: PSI Drift
    c_q3 = add_card(s8, Inches(0.8), Inches(4.5), w_q, h_q)
    q3 = c_q3.text_frame
    q3.margin_left = q3.margin_top = q3.margin_right = Inches(0.25)
    q3.word_wrap = True
    p = q3.paragraphs[0]
    p.text = "Stage 2: Population Stability Index (PSI)"
    p.font.name = "Calibri"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p = q3.add_paragraph()
    p.text = "PSI_j = Σ_{k=1}^5 (Actual_k - Expected_k) · ln(Actual_k / Expected_k)\n\n• Binned across 5 quantiles; avoids KS-test sample collapse.\n• S_PSI = proportion of features exceeding PSI = 0.20."
    p.font.name = "Calibri"
    p.font.size = Pt(10)
    p.font.color.rgb = C_SLATE_BODY

    # Q4: ADWIN Drift
    c_q4 = add_card(s8, Inches(6.8), Inches(4.5), w_q, h_q)
    q4 = c_q4.text_frame
    q4.margin_left = q4.margin_top = q4.margin_right = Inches(0.25)
    q4.word_wrap = True
    p = q4.paragraphs[0]
    p.text = "Stage 2: Adaptive Windowing (ADWIN Streaming)"
    p.font.name = "Calibri"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p = q4.add_paragraph()
    p.text = "ε_cut = sqrt( (1 / 2m) · ln(4 / δ) ),   m = (1/|W0| + 1/|W1|)^(-1)\n\n• Hoeffding bound-driven adaptive sliding window.\n• Automatically flags non-stationary sudden mean shifts (δ=0.002)."
    p.font.name = "Calibri"
    p.font.size = Pt(10)
    p.font.color.rgb = C_SLATE_BODY

    add_notes(s8, "This slide summarizes our core algorithmic formulations. Stage 1 dynamically infers null thresholds at mu + 2 sigma. Stage 2 deploys Isolation Forest with average path length c(n), Population Stability Index partitioned into 5 reference quantiles, and ADWIN utilizing Hoeffding bounds for streaming drift detection.")

    # =========================================================================
    # SLIDE 9: COMPOSITE SCORING & 3-TIER DLQ ROUTING
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_bg(s9, C_BG_LIGHT)
    add_header(s9, "Risk Synthesis & Quarantine", "Composite Risk Scoring & 3-Tier DLQ Routing Policy", "Linear synthesis of multi-perspective scores and automated downstream isolation")

    # Left: Score Formula
    c_sc = add_card(s9, Inches(0.8), Inches(1.9), Inches(5.7), Inches(5.0))
    stf = c_sc.text_frame
    stf.margin_left = stf.margin_top = stf.margin_right = Inches(0.3)
    stf.word_wrap = True

    p = stf.paragraphs[0]
    p.text = "COMPOSITE RISK FORMULATION"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p.space_after = Pt(8)

    p = stf.add_paragraph()
    p.text = "S_comp = 0.35·S_struct + 0.35·S_IF + 0.20·S_PSI + 0.10·S_ADWIN\n\nComponent Weight Rationale:\n• w_struct = 0.35: Immediate penalty for null spikes & schema drift.\n• w_IF = 0.35: High sensitivity to multivariate fraud & covariance shifts.\n• w_PSI = 0.20: Macro continuous feature distribution divergence.\n• w_ADWIN = 0.10: Rapid shock response to temporal concept drift.\n\nCalibration Validation:\nVerified via sensitivity grid search across 4 weighting regimes (Table 6.4 in Report)."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    # Right: 3-Tier Routing Cards
    y_tier = Inches(1.9)
    tiers = [
        ("CLEAN TIER (Score < 0.40)", "Destination: silver.clean_records", "Passed immediately to downstream ML feature stores and executive BI dashboards. Zero operational latency.", C_GREEN_LIGHT, RGBColor(6, 95, 70)),
        ("REVIEW TIER (0.40 ≤ Score < 0.70)", "Destination: dlq.review", "Non-blocking isolation. Pipeline continues unimpeded; async Slack notification dispatched to data engineering team.", C_AMBER_LIGHT, RGBColor(146, 64, 14)),
        ("HIGH RISK TIER (Score ≥ 0.70)", "Destination: dlq.high_risk", "Full pipeline halt for contaminated partition. High-priority PagerDuty incident triggered; audit log persisted in PostgreSQL.", C_RED_LIGHT, RGBColor(153, 27, 27))
    ]

    for t_title, t_dest, t_desc, bg_c, txt_c in tiers:
        c_tr = add_card(s9, Inches(6.8), y_tier, Inches(5.7), Inches(1.5), bg_color=bg_c)
        trtf = c_tr.text_frame
        trtf.margin_left = trtf.margin_top = trtf.margin_right = Inches(0.25)
        trtf.word_wrap = True

        p = trtf.paragraphs[0]
        p.text = t_title
        p.font.name = "Calibri"
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = txt_c

        p_sub = trtf.add_paragraph()
        p_sub.text = f"{t_dest}\n{t_desc}"
        p_sub.font.name = "Calibri"
        p_sub.font.size = Pt(10)
        p_sub.font.color.rgb = C_SLATE_BODY

        y_tier += Inches(1.7)

    add_notes(s9, "Rather than relying on any single fragile detector, PipeGuard computes a severity-weighted composite score: 35% structural, 35% Isolation Forest, 20% PSI, and 10% ADWIN. Based on calibrated thresholds, batches are routed to Silver clean tables, DLQ review with Slack alerts, or High-Risk DLQ with DAG quarantine.")

    # =========================================================================
    # SLIDE 10: BENCHMARK DATASETS & EVALUATION SETUP
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_bg(s10, C_BG_LIGHT)
    add_header(s10, "Empirical Evaluation Setup", "Four Production Benchmark Datasets", "Over 4.08 million records evaluated across diverse real-world anomaly profiles")

    tbl_ds = s10.shapes.add_table(5, 5, Inches(0.8), Inches(1.9), Inches(11.733), Inches(4.8)).table
    tbl_ds.columns[0].width = Inches(2.8)
    tbl_ds.columns[1].width = Inches(1.6)
    tbl_ds.columns[2].width = Inches(1.2)
    tbl_ds.columns[3].width = Inches(2.8)
    tbl_ds.columns[4].width = Inches(3.333)

    ds_headers = ["Dataset Name", "Total Records", "Features", "Domain / Application", "Evaluated Anomaly Profile"]
    for c_idx, h in enumerate(ds_headers):
        cell = tbl_ds.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY_DARK
        cp = cell.text_frame.paragraphs[0]
        cp.text = h
        cp.font.name = "Calibri"
        cp.font.size = Pt(11)
        cp.font.bold = True
        cp.font.color.rgb = C_WHITE

    ds_rows = [
        ["Server Machine Dataset (SMD)", "708,405", "38", "Cloud Server Telemetry", "Real multivariate sensor drift & CPU/RAM anomalies across 28 machines"],
        ["Credit Card Fraud Detection", "284,807", "31", "Financial Transactions", "Real fraud clusters across PCA features V1–V28 & Amount (5% and 10%)"],
        ["NYC Yellow Taxi (Jan 2023)", "3,066,766", "19", "Urban Mobility Telemetry", "70% null spike in trip_distance & real NYE demand surge streaming"],
        ["UCI Adult Census Dataset", "32,561", "15", "Demographic Analytics", "Distributional demographic drift across capital-gain & hours-worked"]
    ]

    for r_idx, row in enumerate(ds_rows):
        for c_idx, val in enumerate(row):
            cell = tbl_ds.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_WHITE
            cp = cell.text_frame.paragraphs[0]
            cp.text = val
            cp.font.name = "Calibri"
            cp.font.size = Pt(10.5)
            if c_idx == 0:
                cp.font.bold = True
                cp.font.color.rgb = C_BLUE
            else:
                cp.font.color.rgb = C_SLATE_BODY

    add_notes(s10, "To ensure scientific rigor, we evaluated PipeGuard across four diverse production datasets spanning financial fraud, cloud server telemetry, urban mobility, and demographics—totaling over 4.08 million records. Crucially, we evaluated on authentic non-injected labels in Credit Card and SMD as well as controlled injection regimes.")

    # =========================================================================
    # SLIDE 11: EMPIRICAL RESULTS — PIPEGUARD VS GREAT EXPECTATIONS (FIGURE 2)
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_bg(s11, C_BG_LIGHT)
    add_header(s11, "Empirical Results & Comparative Analysis", "PipeGuard vs Great Expectations Benchmark (Figure 2)", "Empirical proof of superior detection accuracy and zero false alarm rates")

    # Left: Embed Figure 2
    img_path_f2 = "research/paper/figures/F2_results_rebuilt.png"
    if os.path.exists(img_path_f2):
        s11.shapes.add_picture(img_path_f2, Inches(0.8), Inches(1.9), width=Inches(6.8))

    # Right: Results Card
    c_res = add_card(s11, Inches(7.8), Inches(1.9), Inches(4.733), Inches(5.0))
    rtf = c_res.text_frame
    rtf.margin_left = rtf.margin_top = rtf.margin_right = Inches(0.3)
    rtf.word_wrap = True

    p = rtf.paragraphs[0]
    p.text = "HEAD-TO-HEAD KILLSHOT FINDINGS"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)

    p = rtf.add_paragraph()
    p.text = "1. Credit Card Fraud (5% Contamination):\n   • Great Expectations: DR = 0.000 (Complete Failure)\n   • PipeGuard: DR = 0.884 (FPR = 0.000)\n\n2. Credit Card Fraud (10% Contamination):\n   • Great Expectations: DR = 0.000 (Complete Failure)\n   • PipeGuard: DR = 0.930 (FPR = 0.000)\n\n3. NYC Taxi Streaming Demand Surge:\n   • Great Expectations: DR = 0.909\n   • PipeGuard: DR = 1.000 (MTTD = 1.0 batch)\n\n4. Server Machine Dataset (SMD):\n   • Great Expectations: DR = 0.536\n   • PipeGuard: DR = 0.664 (24% relative gain)\n\n5. Batch-Level Quarantine Decision:\n   • PipeGuard: 100% Batch Recall (DR = 1.00) at τ = 0.28 across all anomaly batches."
    p.font.name = "Calibri"
    p.font.size = Pt(10.5)
    p.font.color.rgb = C_SLATE_BODY

    add_notes(s11, "Figure 2 presents our head-to-head empirical results against Great Expectations. On Credit Card fraud, Great Expectations failed completely with 0% detection because univariate rules cannot capture multidimensional covariance shifts. PipeGuard achieved 88.4% and 93.0% point detection. Furthermore, at the batch level, PipeGuard achieved 100% quarantine recall across all batches at zero false positive rate.")

    # =========================================================================
    # SLIDE 12: 60-RUN COMPONENT ABLATION STUDY (FIGURE 3)
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_bg(s12, C_BG_LIGHT)
    add_header(s12, "Component Sensitivity & Ablation Analysis", "60-Run Component Ablation Study (Figure 3)", "Empirical proof that only the dual-stage ensemble guarantees comprehensive coverage")

    # Left: Embed Figure 3
    img_path_f3 = "research/paper/figures/F3_ablation_rebuilt_v2.png"
    if os.path.exists(img_path_f3):
        s12.shapes.add_picture(img_path_f3, Inches(0.8), Inches(1.9), width=Inches(6.8))

    # Right: Ablation Insights Card
    c_abl = add_card(s12, Inches(7.8), Inches(1.9), Inches(4.733), Inches(5.0))
    abtf = c_abl.text_frame
    abtf.margin_left = abtf.margin_top = abtf.margin_right = Inches(0.3)
    abtf.word_wrap = True

    p = abtf.paragraphs[0]
    p.text = "EMPIRICAL ABLATION INSIGHTS"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)

    p = abtf.add_paragraph()
    p.text = "1. Stage 1 Alone is Blind to Drift:\n   Achieves 100% on null spikes, but exactly 0.000 DR on numerical distribution drift.\n\n2. Isolation Forest Alone is Insufficient:\n   Achieves only 25% on null spikes and suffers a 25% false alarm rate on SMD clean data.\n\n3. Full Dual-Stage Ensemble Synergy:\n   Only the integrated PipeGuard framework achieves 100% detection across all anomaly profiles while maintaining 0% false positive rate.\n\nKey Takeaway:\nNeither structural rules nor ML models suffice alone; dual-stage integration is mathematically mandatory."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    add_notes(s12, "To prove that all components are strictly necessary, we executed a 60-run component ablation study across null, drift, and mixed anomaly regimes. As Figure 3 demonstrates, Stage 1 alone is completely blind to distribution drift (0% DR). Isolation Forest alone misses null spikes. Only the full PipeGuard ensemble delivers 100% detection with zero false alarms.")

    # =========================================================================
    # SLIDE 13: STREAMING CONCEPT DRIFT & CONFUSION MATRICES (FIG 4 & 5)
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_bg(s13, C_BG_LIGHT)
    add_header(s13, "Streaming Drift & Detailed Classification", "Streaming Concept Drift (Fig 4) & Confusion Matrices (Fig 5)", "ADWIN adaptive windowing and per-dataset confusion matrix classification performance")

    # Left: Embed Figure 4 (Streaming)
    img_path_f4 = "research/paper/figures/F4_streaming.png"
    if os.path.exists(img_path_f4):
        s13.shapes.add_picture(img_path_f4, Inches(0.8), Inches(1.9), width=Inches(5.7))

    # Right: Embed Figure 5 (Confusion Matrices)
    img_path_f5 = "research/paper/figures/F5_confusion_matrices_rebuilt.png"
    if os.path.exists(img_path_f5):
        s13.shapes.add_picture(img_path_f5, Inches(6.8), Inches(1.9), width=Inches(5.7))

    add_notes(s13, "On the left, Figure 4 illustrates our 40-batch streaming simulation on NYC Taxi data. ADWIN adapts its window length and immediately flags the New Year's Eve surge at batch 15. On the right, Figure 5 provides our detailed confusion matrices across SMD, Credit Card Fraud, and NYC Taxi streaming, showing pristine precision and recall across regimes.")

    # =========================================================================
    # SLIDE 14: INTERACTIVE RESEARCH SIMULATION PLATFORM SHOWCASE
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_bg(s14, C_BG_LIGHT)
    add_header(s14, "Visual Demonstration Platform", "Interactive Research Simulation Sandbox", "High-fidelity, zero-dependency platform developed for live pipeline observability")

    # 3 Feature Cards
    c_s1 = add_card(s14, Inches(0.8), Inches(1.9), col_w, Inches(5.0), bg_color=C_WHITE)
    tf1 = c_s1.text_frame
    tf1.margin_left = tf1.margin_top = tf1.margin_right = Inches(0.3)
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "RESEARCH DASHBOARD"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)
    p = tf1.add_paragraph()
    p.text = "• 4 KPI Hero Metric Cards (4.08M records, 100% batch recall, <15ms latency).\n• Live Interactive SVG Comparative Detection Chart matching Figure 2.\n• Radial DLQ Routing Risk Gauge calibrated at τ = 0.28.\n• Comprehensive 4-Dataset Benchmark Inventory & 60-Run Ablation Matrix."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    c_s2 = add_card(s14, Inches(0.8) + col_w + gap, Inches(1.9), col_w, Inches(5.0), bg_color=C_GREEN_LIGHT, border_color=C_GREEN)
    tf2 = c_s2.text_frame
    tf2.margin_left = tf2.margin_top = tf2.margin_right = Inches(0.3)
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "LIVE PIPELINE SIMULATION"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_GREEN
    p.space_after = Pt(6)
    p = tf2.add_paragraph()
    p.text = "• Framework Switcher: Toggle between Great Expectations and PipeGuard.\n• Dynamic Dataset & Anomaly Injector.\n• Animated 4-Stage In-DAG Execution Flow (Ingest -> Stage 1 -> Stage 2 -> Routing).\n• Real-Time Killshot Alert showing GE failing on multivariate fraud vs PipeGuard quarantining."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    c_s3 = add_card(s14, Inches(0.8) + (col_w + gap)*2, Inches(1.9), col_w, Inches(5.0), bg_color=C_WHITE)
    tf3 = c_s3.text_frame
    tf3.margin_left = tf3.margin_top = tf3.margin_right = Inches(0.3)
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "STREAMING SCRUBBER & THEMES"
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_BLUE
    p.space_after = Pt(6)
    p = tf3.add_paragraph()
    p.text = "• 40-Microbatch Streaming Timeline with Auto-Play and manual slider stepping.\n• Dual Enterprise Theme Engine (High-contrast Light and Dark mode).\n• 100% Offline, Zero-Network single-file architecture running on localhost:8000."
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = C_SLATE_BODY

    add_notes(s14, "To provide an intuitive visual understanding of our research, we built an interactive simulation platform running locally on localhost:8000. It allows toggling between Great Expectations and PipeGuard to watch data packets flow through each stage in real time, with full streaming scrubbing and dual enterprise theming.")

    # =========================================================================
    # SLIDE 15: TECHNICAL ROADMAP FOR DISSERTATION PHASE 2
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    add_bg(s15, C_BG_LIGHT)
    add_header(s15, "Phase-2 Implementation Plan", "Dissertation Phase – 2 Technical Roadmap", "Technical milestones, deliverables, and architecture evolution for Semester 4")

    p2_milestones = [
        ("Milestone 1: Dynamic Adaptive Weight Tuning (Entropy / RL Bandit)", "Month 1–2", "Replace static weights (0.35/0.35/0.20/0.10) with an information-entropy or multi-armed bandit algorithm that dynamically adapts detector weights based on historical false-alarm telemetry.", C_BLUE_LIGHT, C_BLUE),
        ("Milestone 2: Automated Root-Cause Attribution via SHAP Values", "Month 2–3", "Integrate TreeSHAP explanations into dlq.review tables so data engineers receive exact per-column attribution rankings explaining why a batch was quarantined.", C_WHITE, C_BORDER),
        ("Milestone 3: Distributed Execution via PySpark Airflow Operators", "Month 3–4", "Scale execution from single-node Python workers to distributed PySpark clusters, evaluating horizontal throughput across gigabyte-scale streaming pipelines.", C_WHITE, C_BORDER),
        ("Milestone 4: Production Cloud Deployment (AWS MWAA / GCP) & Final Defense", "Month 4–5", "Deploy PipeGuard in a live cloud environment (AWS MWAA or GCP Cloud Composer); benchmark latency overhead under continuous multi-tenant production load.", C_GREEN_LIGHT, C_GREEN)
    ]

    y_m = Inches(1.9)
    for m_title, m_time, m_desc, bg_c, bdr_c in p2_milestones:
        c_m = add_card(s15, Inches(0.8), y_m, Inches(11.733), Inches(1.15), bg_color=bg_c, border_color=bdr_c)
        mtf = c_m.text_frame
        mtf.margin_left = Inches(0.3)
        mtf.margin_top = Inches(0.18)
        mtf.word_wrap = True

        p = mtf.paragraphs[0]
        p.text = f"{m_title}  "
        p.font.name = "Calibri"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = C_SLATE_HEADER

        r_t = p.add_run()
        r_t.text = f"[{m_time}]"
        r_t.font.bold = True
        r_t.font.color.rgb = C_BLUE

        p_sub = mtf.add_paragraph()
        p_sub.text = m_desc
        p_sub.font.name = "Calibri"
        p_sub.font.size = Pt(10.5)
        p_sub.font.color.rgb = C_SLATE_BODY

        y_m += Inches(1.28)

    add_notes(s15, "In Phase 2, we will elevate PipeGuard into a fully autonomous, enterprise-grade framework. We will implement dynamic entropy-based reweighting, SHAP-based automated root-cause explanation for quarantined batches, distributed PySpark operator execution, and live cloud deployment on AWS MWAA or GCP Cloud Composer.")

    # =========================================================================
    # SLIDE 16: CONCLUSION & ACADEMIC DEFENSE
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    add_bg(s16, C_NAVY_DARK)

    # Conclusion Card Top
    c_conc = add_card(s16, Inches(0.8), Inches(0.8), Inches(11.733), Inches(4.0), bg_color=C_NAVY_SURFACE, border_color=RGBColor(30, 41, 59))
    ctf = c_conc.text_frame
    ctf.margin_left = ctf.margin_top = ctf.margin_right = Inches(0.4)
    ctf.word_wrap = True

    p = ctf.paragraphs[0]
    p.text = "DISSERTATION PHASE – 1 DEFENSE SUMMARY"
    p.font.name = "Calibri"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_CYAN
    p.space_after = Pt(8)

    p = ctf.add_paragraph()
    p.text = "• Complete Objective Fulfillment: All 4 Phase-1 dissertation milestones achieved on schedule.\n• Peer-Reviewed International Validation: Accepted and orally presented at ADCIS-2026 (Certificate Awarded).\n• Baseline Outperformance: 100% batch quarantine recall at 0% false positives, outperforming Great Expectations by 88%–93% on complex fraud.\n• Operational Viability: Imposes <15ms detection latency with seamless 3-tier Dead Letter Queue routing.\n• Reproducible Foundation: Backed by 34-page dissertation report, 4 production datasets, and interactive simulation sandbox."
    p.font.name = "Calibri"
    p.font.size = Pt(12)
    p.font.color.rgb = C_WHITE

    # Key References Bottom
    c_refs = add_card(s16, Inches(0.8), Inches(5.1), Inches(11.733), Inches(1.8), bg_color=C_NAVY_SURFACE, border_color=RGBColor(30, 41, 59))
    rtf = c_refs.text_frame
    rtf.margin_left = rtf.margin_top = rtf.margin_right = Inches(0.4)
    rtf.word_wrap = True

    p = rtf.paragraphs[0]
    p.text = "KEY ACADEMIC REFERENCES"
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = C_GOLD
    p.space_after = Pt(4)

    p = rtf.add_paragraph()
    p.text = "[1] S. Schelter et al., 'Automating large-scale data quality verification,' PVLDB, vol. 11, no. 12, pp. 1783-1794, 2018.\n[2] F. T. Liu et al., 'Isolation-Based Anomaly Detection,' ACM TKDD, vol. 6, no. 1, pp. 3:1-3:39, 2012.\n[3] A. Bifet & R. Gavaldà, 'Learning from Time-Changing Data with Adaptive Windowing,' SIAM SDM, pp. 443-448, 2007.\n[4] A. Narayanan, 'ETL Pipeline Control Plane: Autonomous Data Quality Remediation,' J. Cloud Comp., 2024.\n[5] M. Sojitra, 'Data Observability in Modern Data Pipelines,' IEEE Access, vol. 12, pp. 45120-45135, 2026."
    p.font.name = "Calibri"
    p.font.size = Pt(9.5)
    p.font.color.rgb = RGBColor(203, 213, 225)

    add_notes(s16, "In conclusion, Phase 1 establishes a mathematically rigorous, empirically verified foundation for autonomous data quality observability. We have fulfilled all objectives, published our findings at ADCIS-2026, and clearly mapped our Phase-2 roadmap. Thank you, respected examiners, guides, and faculty. I am now open for your questions.")

    # Save presentation
    output_path = "research/ppt/Phase1_Major_Review_PipeGuard_Presentation.preview.pptx"
    prs.save(output_path)
    print(f"[SUCCESS] Presentation generated successfully: {output_path}")

if __name__ == "__main__":
    build_phase1_major_presentation()
