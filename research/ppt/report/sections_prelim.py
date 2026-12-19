import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from writer import add_title, add_heading1, add_heading2, add_body, add_bullet, add_table_data, set_cell_background, set_table_borders

def build_preliminary_pages(doc):
    # ── 1. TITLE PAGE ──
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(12)
    p1.paragraph_format.space_after = Pt(8)
    r1 = p1.add_run("A DISSERTATION PHASE – 1 (MTCS382) REPORT\nON")
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(14)
    r1.font.bold = True

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(18)
    p_title.paragraph_format.space_after = Pt(24)
    r_title = p_title.add_run("AUTOMATED DETECTION AND QUARANTINE OF DATA QUALITY ANOMALIES IN CLOUD-NATIVE ETL PIPELINES USING UNSUPERVISED MACHINE LEARNING")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(16)
    r_title.font.bold = True

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(14)
    p_sub.paragraph_format.space_after = Pt(6)
    r_sub = p_sub.add_run("Submitted in partial fulfillment of the requirements for the degree of\n")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(12)
    r_deg = p_sub.add_run("MASTER OF TECHNOLOGY\nin\nComputer Science and Engineering")
    r_deg.font.name = 'Times New Roman'
    r_deg.font.size = Pt(13)
    r_deg.font.bold = True

    p_by = doc.add_paragraph()
    p_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_by.paragraph_format.space_before = Pt(18)
    p_by.paragraph_format.space_after = Pt(4)
    r_by = p_by.add_run("by\n")
    r_by.font.name = 'Times New Roman'
    r_by.font.size = Pt(12)
    r_name = p_by.add_run("RENOLD STEPHEN R\n(Register No. [student ID])")
    r_name.font.name = 'Times New Roman'
    r_name.font.size = Pt(13)
    r_name.font.bold = True

    p_guide = doc.add_paragraph()
    p_guide.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_guide.paragraph_format.space_before = Pt(18)
    p_guide.paragraph_format.space_after = Pt(18)
    r_gpre = p_guide.add_run("Under the Guidance of\n")
    r_gpre.font.name = 'Times New Roman'
    r_gpre.font.size = Pt(12)
    r_gi = p_guide.add_run("Dr. Karthikeyan H\n")
    r_gi.font.name = 'Times New Roman'
    r_gi.font.size = Pt(13)
    r_gi.font.bold = True
    r_and = p_guide.add_run("and\n")
    r_and.font.name = 'Times New Roman'
    r_and.font.size = Pt(12)
    r_ge = p_guide.add_run("Dr. Diana Jeba Jingle I")
    r_ge.font.name = 'Times New Roman'
    r_ge.font.size = Pt(13)
    r_ge.font.bold = True

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(28)
    p_inst.paragraph_format.space_after = Pt(0)
    r_dept = p_inst.add_run("Department of Computer Science and Engineering\nSchool of Engineering and Technology\n")
    r_dept.font.name = 'Times New Roman'
    r_dept.font.size = Pt(13)
    r_dept.font.bold = True
    r_univ = p_inst.add_run("CHRIST (Deemed to be University), Kumbalgodu, Bangalore - 560 074\n")
    r_univ.font.name = 'Times New Roman'
    r_univ.font.size = Pt(13)
    r_univ.font.bold = True
    r_date = p_inst.add_run("October - 2026")
    r_date.font.name = 'Times New Roman'
    r_date.font.size = Pt(12)
    r_date.font.bold = True

    doc.add_page_break()

    # ── 2. CERTIFICATE ──
    p_chdr = doc.add_paragraph()
    p_chdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_chdr = p_chdr.add_run("School of Engineering and Technology\nDepartment of Computer Science and Engineering")
    r_chdr.font.name = 'Times New Roman'
    r_chdr.font.size = Pt(13)
    r_chdr.font.bold = True

    p_ctitle = doc.add_paragraph()
    p_ctitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ctitle.paragraph_format.space_before = Pt(16)
    p_ctitle.paragraph_format.space_after = Pt(20)
    r_ctitle = p_ctitle.add_run("CERTIFICATE")
    r_ctitle.font.name = 'Times New Roman'
    r_ctitle.font.size = Pt(16)
    r_ctitle.font.bold = True

    add_body(doc, "This is to certify that Renold Stephen R (Register No. [student ID]) has successfully completed the Dissertation Phase – 1 (MTCS382) entitled “Automated Detection and Quarantine of Data Quality Anomalies in Cloud-Native ETL Pipelines Using Unsupervised Machine Learning” in partial fulfillment for the award of Master of Technology in Computer Science and Engineering during the academic year 2026–2027.")

    p_space = doc.add_paragraph()
    p_space.paragraph_format.space_before = Pt(40)

    # Table for guide signatures
    tbl_cert = doc.add_table(rows=3, cols=2)
    tbl_cert.alignment = WD_TABLE_ALIGNMENT.CENTER
    c00 = tbl_cert.cell(0, 0)
    c01 = tbl_cert.cell(0, 1)
    c00.paragraphs[0].add_run("_______________________________\nDr. Karthikeyan H\nInternal Guide\nAssistant Professor, Dept. of CSE\nCHRIST (Deemed to be University)").font.name = 'Times New Roman'
    c01.paragraphs[0].add_run("_______________________________\nDr. Diana Jeba Jingle I\nExternal Guide\nAssociate Professor\nResearch Supervisor").font.name = 'Times New Roman'

    p_hod_space = doc.add_paragraph()
    p_hod_space.paragraph_format.space_before = Pt(50)
    p_hod = doc.add_paragraph()
    p_hod.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_hod = p_hod.add_run("_______________________________\nDr. Balamurugan M\nHead of the Department\nDepartment of Computer Science and Engineering\nSchool of Engineering and Technology\nCHRIST (Deemed to be University), Bangalore")
    r_hod.font.name = 'Times New Roman'
    r_hod.font.bold = True

    doc.add_page_break()

    # ── 3. BONAFIDE CERTIFICATE ──
    p_bhdr = doc.add_paragraph()
    p_bhdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_bhdr = p_bhdr.add_run("School of Engineering and Technology\nDepartment of Computer Science and Engineering")
    r_bhdr.font.name = 'Times New Roman'
    r_bhdr.font.size = Pt(13)
    r_bhdr.font.bold = True

    p_btitle = doc.add_paragraph()
    p_btitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_btitle.paragraph_format.space_before = Pt(16)
    p_btitle.paragraph_format.space_after = Pt(20)
    r_btitle = p_btitle.add_run("BONAFIDE CERTIFICATE")
    r_btitle.font.name = 'Times New Roman'
    r_btitle.font.size = Pt(16)
    r_btitle.font.bold = True

    add_body(doc, "This is to certify that this Dissertation Phase – 1 (MTCS382) titled “Automated Detection and Quarantine of Data Quality Anomalies in Cloud-Native ETL Pipelines Using Unsupervised Machine Learning” is the bonafide work of:")

    tbl_stud = doc.add_table(rows=2, cols=2)
    tbl_stud.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_stud)
    tbl_stud.cell(0, 0).paragraphs[0].add_run("Candidate Name").font.bold = True
    tbl_stud.cell(0, 1).paragraphs[0].add_run("Register Number").font.bold = True
    tbl_stud.cell(1, 0).paragraphs[0].add_run("Renold Stephen R")
    tbl_stud.cell(1, 1).paragraphs[0].add_run("[student ID]")
    set_cell_background(tbl_stud.cell(0, 0), "E8EEF5")
    set_cell_background(tbl_stud.cell(0, 1), "E8EEF5")

    p_ex_space = doc.add_paragraph()
    p_ex_space.paragraph_format.space_before = Pt(36)
    add_heading2(doc, "Examiners [Name and Signature]:")

    tbl_ex = doc.add_table(rows=3, cols=2)
    tbl_ex.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_ex)
    tbl_ex.cell(0, 0).paragraphs[0].add_run("Internal Examiner:").font.bold = True
    tbl_ex.cell(0, 1).paragraphs[0].add_run("External Examiner:").font.bold = True
    tbl_ex.cell(1, 0).paragraphs[0].add_run("Name: _______________________\nSignature: __________________\nDate: _______________________")
    tbl_ex.cell(1, 1).paragraphs[0].add_run("Name: _______________________\nSignature: __________________\nDate: _______________________")
    tbl_ex.cell(2, 0).paragraphs[0].add_run("Name of Candidate: Renold Stephen R")
    tbl_ex.cell(2, 1).paragraphs[0].add_run("Register Number: [student ID]")

    doc.add_page_break()

    # ── 4. ACKNOWLEDGEMENT ──
    add_title(doc, "ACKNOWLEDGEMENT")
    add_body(doc, "I would like to thank CHRIST (Deemed to be University) the Vice Chancellor, Dr. Rev. Fr. Jose C. C., the Pro Vice Chancellor, Dr. Rev. Fr. Viju P.D., the Director, School of Engineering and Technology, Dr. Rev. Fr. Jiby Jose E., the Assistant Director, School of Engineering and Technology, Rev. Fr. Shijin P.J., the Dean, School of Engineering and Technology, Dr. Raghunandan Kumar R, and the Associate Dean, School of Engineering and Technology, Dr. E. A. Mary Anita for their kind patronage and institutional support.")
    add_body(doc, "I would like to express my sincere gratitude and appreciation to the Head of the Department of Computer Science and Engineering, School of Engineering and Technology, Dr Balamurugan M, for providing the technical infrastructure, laboratory facilities, and encouragement to pursue this research.")
    add_body(doc, "I also take this opportunity to express a deep sense of gratitude to Dr Ravindra Kumar Singh, PG Coordinator, and Dr Natarajan K, Project Coordinator, Department of Computer Science and Engineering, School of Engineering and Technology, for their continuous academic reviews, constructive feedback, and schedule monitoring.")
    add_body(doc, "I am profoundly grateful to my internal supervisor, Dr. Karthikeyan H, Assistant Professor, Department of Computer Science and Engineering, whose insightful technical critique, architectural guidance, and constant mentoring made this work possible. His demanding standards of empirical rigor significantly shaped the formulation of PipeGuard.")
    add_body(doc, "I express my deep gratitude to my external guide, Dr. Diana Jeba Jingle I, for her invaluable guidance, rigorous peer-review perspective, and critical suggestions in structuring the comparative experimental benchmarks and paper manuscript.")
    add_body(doc, "Finally, I thank my family, peers, and fellow researchers whose support sustained my dedication throughout this dissertation research.")

    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(30)
    r_s = p_sig.add_run("Renold Stephen R\nRegister No: [student ID]\nDepartment of CSE, CHRIST University")
    r_s.font.name = 'Times New Roman'
    r_s.font.bold = True

    doc.add_page_break()

    # ── 5. DECLARATION ──
    add_title(doc, "DECLARATION")
    add_body(doc, "I, Renold Stephen R, hereby declare that the Dissertation Phase – 1 (MTCS382) report titled “Automated Detection and Quarantine of Data Quality Anomalies in Cloud-Native ETL Pipelines Using Unsupervised Machine Learning” is an authentic record of original project work undertaken by me for the award of the degree of Master of Technology in Computer Science and Engineering. I have completed this study under the supervision of Dr. Karthikeyan H, Department of Computer Science and Engineering, School of Engineering and Technology, CHRIST (Deemed to be University), Bangalore and Dr. Diana Jeba Jingle I.")
    add_body(doc, "I further declare that this dissertation report has not been submitted for the award of any degree, diploma, associateship, fellowship, or other technical title anywhere else in this or any other university.")

    p_dec_dt = doc.add_paragraph()
    p_dec_dt.paragraph_format.space_before = Pt(30)
    p_dec_dt.add_run("Place: School of Engineering and Technology, CHRIST (Deemed to be University), Bengaluru\nDate: October 2026").font.name = 'Times New Roman'

    p_dec_sig = doc.add_paragraph()
    p_dec_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_dec_sig.paragraph_format.space_before = Pt(20)
    r_dsig = p_dec_sig.add_run("Renold Stephen R\nRegister No. [student ID]")
    r_dsig.font.name = 'Times New Roman'
    r_dsig.font.bold = True

    doc.add_page_break()

    # ── 6. ABSTRACT ──
    add_title(doc, "ABSTRACT")
    add_body(doc, "Cloud-native extract-transform-load (ETL) pipelines increasingly rely on data quality monitoring frameworks that are either rule-based, requiring manually authored constraints that fail to adapt as underlying distributions evolve, or proprietary machine learning (ML) platforms, which remain closed-source, cost-prohibitive, and absent from peer-reviewed academic literature. To date, no open-source, peer-reviewed, ML-based framework for ETL-native data quality monitoring has been empirically validated against real-world production datasets. This dissertation presents PipeGuard, a dual-stage unsupervised data quality assurance framework implemented natively as Apache Airflow operators, combining automated schema-aware structural checks with an unsupervised ML ensemble consisting of Isolation Forest, Population Stability Index (PSI), and ADWIN concept-drift detection. PipeGuard computes a severity-weighted composite risk score per batch and dynamically routes anomalous records to an automated three-tiered quarantine queue—completely eliminating the need for hardcoded per-column rules.")
    add_body(doc, "PipeGuard was empirically evaluated against Great Expectations, the prevailing open-source rule-based baseline, across four benchmark datasets representing diverse failure regimes: the Server Machine Dataset (SMD, 28 machines, 708K rows), Kaggle Credit Card Fraud (284K rows with real fraud labels), New York City Taxi Trip Data (3.06M rows in a streaming simulation), and the UCI Adult Census dataset (32K rows). PipeGuard achieved a 100% batch-level Detection Rate (DR = 1.00) at zero False Positive Rate (FPR = 0.00) across all controlled anomaly evaluations. On real non-injected Credit Card fraud distributions, PipeGuard achieved a DR of 0.884 to 0.930, whereas Great Expectations failed completely (DR = 0.00) because subtle multivariate deviations remained within univariate rule bounds. In a 40-batch time-series streaming simulation on NYC Taxi data, PipeGuard successfully identified an authentic demand-surge anomaly that Great Expectations overlooked, with zero false alarms. A systematic 60-run component ablation study across null, distribution shift, and mixed anomaly regimes established that only the dual-stage composite framework guarantees comprehensive anomaly coverage. PipeGuard establishes an open-source, reproducible, and mathematically grounded foundation for autonomous, self-healing cloud data engineering pipelines.")
    
    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.space_before = Pt(12)
    r_kw_title = p_kw.add_run("Keywords: ")
    r_kw_title.font.name = 'Times New Roman'
    r_kw_title.font.bold = True
    r_kw = p_kw.add_run("Data Quality, Anomaly Detection, Cloud-Native ETL, Unsupervised Machine Learning, Isolation Forest, Population Stability Index, Concept Drift, Dead Letter Queue, Apache Airflow.")
    r_kw.font.name = 'Times New Roman'
    r_kw.font.italic = True

    doc.add_page_break()

    # ── 7. TABLE OF CONTENTS ──
    add_title(doc, "TABLE OF CONTENTS")
    toc_data = [
        ("Certificate", "ii"),
        ("Bonafide Certificate", "iii"),
        ("Acknowledgement", "iv"),
        ("Declaration", "v"),
        ("Abstract", "vi"),
        ("List of Figures", "viii"),
        ("List of Tables", "ix"),
        ("Glossary", "x"),
        ("CHAPTER 1: INTRODUCTION", "1"),
        ("    1.1 Evolution of Cloud-Native Data Engineering Pipelines", "1"),
        ("    1.2 The Silent Crisis of Data Quality Degradation", "2"),
        ("    1.3 Critical Limitations of Contemporary Approaches", "3"),
        ("    1.4 Research Motivation and Proposed Paradigm", "4"),
        ("    1.5 Major Research Contributions", "5"),
        ("    1.6 Organization of the Dissertation Report", "6"),
        ("CHAPTER 2: LITERATURE SURVEY", "7"),
        ("    2.1 Rule-Based and Declarative Validation Frameworks", "7"),
        ("    2.2 Unsupervised Machine Learning for Tabular Anomaly Detection", "9"),
        ("    2.3 Distributional Shift and Streaming Concept Drift Detection", "11"),
        ("    2.4 Contemporary Cloud Observability and Self-Healing Systems", "13"),
        ("    2.5 Critical Analysis of Closest Prior Work: Narayanan (2024)", "15"),
        ("    2.6 Comparative Analysis & Research Gap Identification Matrix", "16"),
        ("CHAPTER 3: PROBLEM FORMULATION & OBJECTIVES", "19"),
        ("    3.1 Formal Problem Statement & Mathematical Definition", "19"),
        ("    3.2 Research Questions", "20"),
        ("    3.3 Research Objectives", "21"),
        ("    3.4 Operational Scope, Assumptions, and Boundary Constraints", "22"),
        ("CHAPTER 4: PROPOSED METHODOLOGY", "23"),
        ("    4.1 End-to-End System Architecture Overview", "23"),
        ("    4.2 Stage 1: Structural Quality Validation & Schema Inference", "25"),
        ("    4.3 Stage 2: Semantic Quality Validation via ML Ensemble", "27"),
        ("        4.3.1 Multivariate Anomaly Detection: Isolation Forest", "27"),
        ("        4.3.2 Distributional Drift Detection: Population Stability Index", "28"),
        ("        4.3.3 Streaming Concept Drift Monitoring: ADWIN", "29"),
        ("    4.4 Composite Anomaly Scoring Mathematical Formulation", "30"),
        ("    4.5 Risk-Tiered Dead Letter Queue (DLQ) Quarantine Routing", "32"),
        ("CHAPTER 5: SYSTEM DESIGN AND IMPLEMENTATION", "34"),
        ("    5.1 Software Technology Stack & Infrastructure Setup", "34"),
        ("    5.2 Apache Airflow Custom Operator Implementation", "36"),
        ("    5.3 Relational Schema Design & Audit Persistence in PostgreSQL", "38"),
        ("    5.4 Transformation & Materialization Pipeline using dbt Core", "39"),
        ("    5.5 Controlled Anomaly Injection Framework", "40"),
        ("    5.6 Interactive Simulation Sandbox Architecture", "41"),
        ("CHAPTER 6: RESULTS AND DISCUSSION", "43"),
        ("    6.1 Benchmark Evaluation Datasets Profile", "43"),
        ("    6.2 Comparative Performance: PipeGuard vs. Great Expectations", "45"),
        ("    6.3 Sequential Streaming Simulation & Early MTTD Detection", "47"),
        ("    6.4 Component Ablation Study across Anomaly Regimes", "49"),
        ("    6.5 Static Weight Sensitivity Analysis", "52"),
        ("    6.6 Fine-Grained Confusion Matrix & Error Breakdown", "53"),
        ("    6.7 Limitations and Threats to Validity", "55"),
        ("CHAPTER 7: CONCLUSION & FUTURE SCOPE", "57"),
        ("    7.1 Fulfillment of Phase 1 Dissertation Objectives", "57"),
        ("    7.2 Summary of Technical Findings", "58"),
        ("    7.3 Technical Roadmap for Dissertation Phase 2", "59"),
        ("REFERENCES", "61")
    ]
    
    tbl_toc = doc.add_table(rows=len(toc_data) + 1, cols=2)
    tbl_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_toc.cell(0, 0).paragraphs[0].add_run("Title / Content").font.bold = True
    tbl_toc.cell(0, 1).paragraphs[0].add_run("Page No.").font.bold = True
    set_cell_background(tbl_toc.cell(0, 0), "E8EEF5")
    set_cell_background(tbl_toc.cell(0, 1), "E8EEF5")
    
    for idx, (title, pg) in enumerate(toc_data):
        c0 = tbl_toc.cell(idx + 1, 0)
        c1 = tbl_toc.cell(idx + 1, 1)
        r0 = c0.paragraphs[0].add_run(title)
        r1 = c1.paragraphs[0].add_run(pg)
        r0.font.name = 'Times New Roman'
        r1.font.name = 'Times New Roman'
        if "CHAPTER" in title or "REFERENCES" in title:
            r0.font.bold = True
            r1.font.bold = True
        c1.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
        
    for r in tbl_toc.rows:
        r.cells[0].width = Inches(5.1)
        r.cells[1].width = Inches(0.8)
    set_table_borders(tbl_toc)

    doc.add_page_break()

    # ── 8. LIST OF FIGURES ──
    add_title(doc, "LIST OF FIGURES")
    fig_data = [
        ("Figure 1.1", "Conceptual Position of PipeGuard in Modern Data Engineering Workflows", "5"),
        ("Figure 4.1", "End-to-End PipeGuard Cloud-Native Architecture and Execution Pipeline", "24"),
        ("Figure 4.2", "Detailed Dual-Stage Detection and Dead Letter Queue Routing Workflow", "31"),
        ("Figure 5.1", "Apache Airflow DAG Execution Graph for the pipeguard_main Workflow", "37"),
        ("Figure 5.2", "Live Interactive Pipeline Simulation Sandbox Interface", "42"),
        ("Figure 6.1", "Detection Rate (DR) and False Positive Rate (FPR) Comparison vs. Great Expectations", "46"),
        ("Figure 6.2", "Component Ablation Study across Null Spikes, Distribution Shifts, and Mixed Anomalies", "50"),
        ("Figure 6.3", "Dynamic 40-Batch Streaming Simulation over NYC Taxi Trip Data", "48"),
        ("Figure 6.4", "Confusion Matrices for SMD, Credit Card Fraud, and Streaming NYC Taxi Batches", "54")
    ]
    tbl_lof = doc.add_table(rows=len(fig_data) + 1, cols=3)
    tbl_lof.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_lof)
    tbl_lof.cell(0, 0).paragraphs[0].add_run("Figure No.").font.bold = True
    tbl_lof.cell(0, 1).paragraphs[0].add_run("Figure Title").font.bold = True
    tbl_lof.cell(0, 2).paragraphs[0].add_run("Page No.").font.bold = True
    set_cell_background(tbl_lof.cell(0, 0), "E8EEF5")
    set_cell_background(tbl_lof.cell(0, 1), "E8EEF5")
    set_cell_background(tbl_lof.cell(0, 2), "E8EEF5")

    for idx, (fno, ftitle, pg) in enumerate(fig_data):
        c0 = tbl_lof.cell(idx + 1, 0)
        c1 = tbl_lof.cell(idx + 1, 1)
        c2 = tbl_lof.cell(idx + 1, 2)
        c0.paragraphs[0].add_run(fno).font.name = 'Times New Roman'
        c1.paragraphs[0].add_run(ftitle).font.name = 'Times New Roman'
        c2.paragraphs[0].add_run(pg).font.name = 'Times New Roman'
        c2.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

    for r in tbl_lof.rows:
        r.cells[0].width = Inches(1.2)
        r.cells[1].width = Inches(4.0)
        r.cells[2].width = Inches(0.7)

    doc.add_page_break()

    # ── 9. LIST OF TABLES ──
    add_title(doc, "LIST OF TABLES")
    tbl_list_data = [
        ("Table 2.1", "Comparative Taxonomy of Modern Data Quality and Anomaly Detection Systems", "16"),
        ("Table 2.2", "Systematic Research Gap Identification Matrix", "18"),
        ("Table 4.1", "Composite Score Weight Distribution and Component Detector Formulations", "30"),
        ("Table 4.2", "Dead Letter Queue (DLQ) Risk Tiers and Downstream Routing Destinations", "33"),
        ("Table 5.1", "Software Technology Stack and Production Execution Environment Specifications", "35"),
        ("Table 6.1", "Benchmark Evaluation Datasets Profile and Anomaly Regimes", "44"),
        ("Table 6.2", "Comparative Empirical Performance: PipeGuard vs. Great Expectations", "45"),
        ("Table 6.3", "Comprehensive 60-Run Architectural Ablation Study Matrix", "51"),
        ("Table 6.4", "Weight Sensitivity Analysis across Diverse Score Formulations", "53")
    ]
    tbl_lot = doc.add_table(rows=len(tbl_list_data) + 1, cols=3)
    tbl_lot.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_lot)
    tbl_lot.cell(0, 0).paragraphs[0].add_run("Table No.").font.bold = True
    tbl_lot.cell(0, 1).paragraphs[0].add_run("Table Caption / Description").font.bold = True
    tbl_lot.cell(0, 2).paragraphs[0].add_run("Page No.").font.bold = True
    set_cell_background(tbl_lot.cell(0, 0), "E8EEF5")
    set_cell_background(tbl_lot.cell(0, 1), "E8EEF5")
    set_cell_background(tbl_lot.cell(0, 2), "E8EEF5")

    for idx, (tno, ttitle, pg) in enumerate(tbl_list_data):
        c0 = tbl_lot.cell(idx + 1, 0)
        c1 = tbl_lot.cell(idx + 1, 1)
        c2 = tbl_lot.cell(idx + 1, 2)
        c0.paragraphs[0].add_run(tno).font.name = 'Times New Roman'
        c1.paragraphs[0].add_run(ttitle).font.name = 'Times New Roman'
        c2.paragraphs[0].add_run(pg).font.name = 'Times New Roman'
        c2.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

    for r in tbl_lot.rows:
        r.cells[0].width = Inches(1.2)
        r.cells[1].width = Inches(4.0)
        r.cells[2].width = Inches(0.7)

    doc.add_page_break()

    # ── 10. GLOSSARY ──
    add_title(doc, "GLOSSARY")
    glossary_data = [
        ("ETL", "Extract, Transform, Load: Data pipeline paradigm extracting from sources, transforming, and loading into targets."),
        ("ELT", "Extract, Load, Transform: Modern cloud data pipeline where transformations occur inside the destination data warehouse."),
        ("DLQ", "Dead Letter Queue: An isolation queue where corrupted or anomalous data payloads are isolated to prevent corruption."),
        ("IF", "Isolation Forest: An unsupervised tree-based algorithm that isolates anomalies by recursive random feature partitioning."),
        ("PSI", "Population Stability Index: A statistical metric quantifying divergence between reference and target population distributions."),
        ("ADWIN", "Adaptive Windowing: An algorithm tracking concept drift on streaming numerical series using variable-sized windows."),
        ("KS-Test", "Kolmogorov-Smirnov Test: Non-parametric two-sample test comparing continuous probability distributions."),
        ("DAG", "Directed Acyclic Graph: Formal structural definition of workflow execution graphs in Apache Airflow."),
        ("XCom", "Cross-Communication: Apache Airflow inter-task metadata sharing and state broadcasting mechanism."),
        ("dbt", "Data Build Tool: Modern data transformation tool compiling modular SQL models into analytical views and tables."),
        ("DR", "Detection Rate (Recall): True Positives / (True Positives + False Negatives); proportion of true anomalies detected."),
        ("FPR", "False Positive Rate: False Positives / (False Positives + True Negatives); proportion of clean samples falsely flagged."),
        ("MTTD", "Mean Time To Detect: Average elapsed processing time or batch index until an anomaly is first flagged."),
        ("PCA", "Principal Component Analysis: Linear dimensionality reduction technique projecting features onto orthogonal axes."),
        ("SMD", "Server Machine Dataset: A 5-week multivariate time-series telemetry benchmark from 28 Internet server clusters."),
        ("TFX", "TensorFlow Extended: Google's production machine learning pipeline framework containing TFDV quality validation.")
    ]
    tbl_glo = doc.add_table(rows=len(glossary_data) + 1, cols=2)
    tbl_glo.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_glo)
    tbl_glo.cell(0, 0).paragraphs[0].add_run("Term / Acronym").font.bold = True
    tbl_glo.cell(0, 1).paragraphs[0].add_run("Definition & Technical Context").font.bold = True
    set_cell_background(tbl_glo.cell(0, 0), "E8EEF5")
    set_cell_background(tbl_glo.cell(0, 1), "E8EEF5")

    for idx, (term, defn) in enumerate(glossary_data):
        c0 = tbl_glo.cell(idx + 1, 0)
        c1 = tbl_glo.cell(idx + 1, 1)
        r0 = c0.paragraphs[0].add_run(term)
        r0.font.name = 'Times New Roman'
        r0.font.bold = True
        r1 = c1.paragraphs[0].add_run(defn)
        r1.font.name = 'Times New Roman'

    for r in tbl_glo.rows:
        r.cells[0].width = Inches(1.3)
        r.cells[1].width = Inches(4.6)

    doc.add_page_break()
