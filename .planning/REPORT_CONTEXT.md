# PipeGuard — M.Tech Dissertation Phase 1 Report Context & Specifications
> **Purpose:** Master reference for drafting the complete Phase 1 Dissertation Report (MTCS382) for CHRIST (Deemed to be University).  
> **Source Sample:** `research/ppt/report/M.Tech-CSE_Dissertation Phase - 1 Report Sample.docx`  
> **Date:** October 2026

---

## 1. Academic & Administrative Metadata

| Field | Detail |
|---|---|
| **Course Code & Title** | MTCS382: A DISSERTATION PHASE – 1 REPORT |
| **Project Title** | Automated Detection and Quarantine of Data Quality Anomalies in Cloud-Native ETL Pipelines Using Unsupervised Machine Learning |
| **Degree** | Master of Technology in Computer Science and Engineering |
| **Department** | Department of Computer Science and Engineering |
| **School** | School of Engineering and Technology |
| **University** | CHRIST (Deemed to be University), Kumbalgodu, Bangalore - 560 074 |
| **Month & Year** | October-2026 |
| **Candidate Name** | Renold Stephen R |
| **Register Number** | [student ID] |
| **Internal Guide** | Dr. Karthikeyan H, Department of Computer Science and Engineering |
| **External Guide** | Dr. Diana Jeba Jingle I |
| **Head of Department** | Dr. Balamurugan M |
| **PG Coordinator** | Dr. Ravindra Kumar Singh |
| **Project Coordinator** | Dr. Natarajan K |
| **University Officials (for Acknowledgement)** | - Vice Chancellor: Dr. Rev. Fr. Jose C. C.<br>- Pro Vice Chancellor: Dr. Rev. Fr. Viju P.D.<br>- Director (SET): Dr. Rev. Fr. Jiby Jose E.<br>- Asst. Director (SET): Rev. Fr. Shijin P.J.<br>- Dean (SET): Dr. Raghunandan Kumar R<br>- Associate Dean (SET): Dr. E. A. Mary Anita |

---

## 2. University Formatting & Typographical Specifications

| Parameter | Guideline Requirement |
|---|---|
| **Font Family** | Times New Roman (strictly throughout the entire document) |
| **Chapter Titles** | 16 pt, Bold, Centered / Left, Times New Roman |
| **Sub-headings (1.1, 2.1)** | 14 pt, Bold, Left-aligned, Times New Roman |
| **Sub-sub headings (1.1.1)** | 12 pt, Bold, Left-aligned, Times New Roman |
| **Body Paragraph Text** | 12 pt, Regular, Times New Roman |
| **Line Spacing** | 1.5 line spacing |
| **Paragraph Alignment** | Justified (both left and right edges aligned) |
| **Margins** | **Left:** 1.75 inches (binding margin)<br>**Right:** 0.75 inches<br>**Top:** 1.0 inch<br>**Bottom:** 1.0 inch |
| **Pagination** | - Preliminary pages (Title through Glossary): Roman numerals (i, ii, iii...)<br>- Chapters (Chapter 1 onwards): Arabic numerals (1, 2, 3...) centered at bottom |
| **Total Report Volume** | ~30+ pages excluding preliminary pages and appendices |

---

## 3. Recommended Chapter Breakdown & Page Budget

| Section / Chapter | Target Pages | Core Content & Assets |
|---|---|---|
| **Preliminary Pages** | 8–10 pages | Title page, Certificate, Bonafide Certificate, Acknowledgement, Declaration, Abstract, Table of Contents, List of Figures, List of Tables, Glossary. |
| **Chapter 1: Introduction** | 3–5 pages | Cloud ETL evolution, scale challenges, data quality degradation, compounding downstream errors, limitations of manual rules vs. proprietary ML, motivation, report organization. |
| **Chapter 2: Literature Survey** | 5–10 pages | 4 thematic review sections (Rule-based, ML anomaly detection, Drift detection, ETL-native platforms), in-depth analysis of closest prior work (Narayanan 2024), comparative research gap matrix table. |
| **Chapter 3: Problem Formulation** | 2–3 pages | Mathematical formalization of unsupervised risk scoring $S(B) \in [0, 1]$, 3 formal Research Questions (RQs), 4 Research Objectives, project scope and assumptions. |
| **Chapter 4: Methodology** | 5–6 pages | Dual-stage pipeline architecture, Stage 1 auto-schema inference ($\mu \pm 2\sigma$), Stage 2 multi-detector ensemble (IF + PSI + ADWIN), composite scoring equation, 3-tier DLQ quarantine routing. |
| **Chapter 5: Design and Implementation** | 5–6 pages | Tech stack (Airflow 2.9, dbt Core 1.8, PostgreSQL 15, Docker), custom Airflow operators (`StructuralCheckOperator`, `SemanticCheckOperator`), database audit schemas, controlled anomaly injection framework, live interactive demo architecture. |
| **Chapter 6: Results and Discussion** | 5–8 pages | 4 benchmark datasets (NYC Taxi, Credit Card, SMD, UCI Census), comparative results vs Great Expectations (100% DR, 0.00 FPR), 40-batch streaming simulation, 60-run component ablation study, weight sensitivity, limitations. |
| **Chapter 7: Conclusion & Future Scope** | 2–3 pages | Fulfillment of Phase 1 objectives, technical summary, roadmap for Phase 2 (dynamic weight adaptation, distributed Spark scaling). |
| **References** | 2–3 pages | 18+ formal academic citations (IEEE format). |

---

## 4. Figures and Visual Assets Available

1. **Figure 1.1 / 4.1**: System Architecture Diagram (`research/paper/figures/F1_architecture_fix.png`)
2. **Figure 6.1**: Detection Rate and False Positive Rate Benchmark (`research/paper/figures/F2_results_rebuilt.png`)
3. **Figure 6.2**: Component Ablation Study across Anomaly Regimes (`research/paper/figures/F3_ablation_rebuilt_v2.png`)
4. **Figure 6.3**: Time-Series Streaming Simulation over 40 Batches (`research/paper/figures/F4_streaming.png` / `experiments/results/streaming_plot.png`)
5. **Figure 6.4**: Detailed Confusion Matrices across Datasets (`research/paper/figures/F5_confusion_matrices_rebuilt.png`)
6. **Figure 5.1**: Live Interactive Simulation Sandbox UI

---

## 5. Tables Available

1. **Table 2.1**: Comparative Literature Review Taxonomy (Deequ, TFX, PSI, ADWIN, Narayanan, etc.)
2. **Table 2.2**: Comprehensive Research Gap Matrix
3. **Table 4.1**: Composite Score Weight Allocations and Detector Responsibilities
4. **Table 4.2**: DLQ Quarantine Risk Tiers and Target Materializations
5. **Table 6.1**: Benchmark Datasets Summary Statistics
6. **Table 6.2**: PipeGuard vs. Great Expectations Performance Comparison
7. **Table 6.3**: 60-Run Architectural Ablation Study Matrix
8. **Table 6.4**: Weight Sensitivity Matrix across Diverse Configurations

---

*Status: All content, data, figures, administrative details, and formatting requirements are verified and ready for generation.*
