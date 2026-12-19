# M.TECH DISSERTATION PHASE – 1 (MTCS382)
## ANSWER BOOKLET HANDWRITTEN WRITE-UP MASTER CHEAT-SHEET
**Student:** Renold Stephen R | **Register No:** [student ID] | **Class:** 3MTCS
**Department:** Computer Science and Engineering, CHRIST (Deemed to be University), Bangalore
**Guides:** Dr. Karthikeyan H (Internal Guide) & Dr. Diana Jeba Jingle I (Research Supervisor)
**Examination Date:** Monday, October 12, 2026 (Major Viva-Voce Examination)

---

> ### 📌 INSTRUCTIONS FOR WRITING IN THE ANSWER BOOKLET
> 1. Write the **5 main headings** clearly with an underline or black pen.
> 2. Ensure all **mathematical equations** ($S_{\text{comp}}$, $S_{\text{IF}}$, $PSI$, $\tau_{\text{crit}}$) are written legibly with symbols clearly defined.
> 3. Emphasize the **empirical killshot metrics** (Credit Card Fraud: 0.884 vs 0.000) and your **ADCIS-2026 International Conference Presentation**.

---

## 1. ABSTRACT

Cloud-native extract-transform-load (ETL) pipelines increasingly suffer from Silent Data Corruption (SDC), where subtle multivariate anomalies and concept drift evade conventional static rules. Contemporary frameworks rely either on manual, per-column declarative rules (e.g., Great Expectations) that fail under distribution shift, or costly closed-source proprietary platforms. This dissertation presents **PipeGuard**, a dual-stage, unsupervised, in-DAG data quality assurance framework implemented natively as Apache Airflow operators.

Stage 1 executes automated, schema-aware structural validation with dynamically calibrated null thresholds ($\mu_{\text{null}} + 2\sigma_{\text{null}}$). Stage 2 deploys an unsupervised machine learning ensemble combining Isolation Forest ($S_{\text{IF}}$), Population Stability Index ($S_{\text{PSI}}$), and ADWIN concept-drift detection ($S_{\text{ADWIN}}$). PipeGuard synthesizes these signals into a calibrated composite risk score ($S_{\text{comp}} \in [0, 1]$) and autonomously routes anomalous batches into a three-tiered Dead Letter Queue (DLQ: Clean, Review, High-Risk) without halting healthy workflows.

Evaluated across four real-world benchmarks (>4.08M records)—including Server Machine Dataset (SMD), Kaggle Credit Card Fraud, NYC Taxi, and UCI Census—PipeGuard achieved 100% batch quarantine detection ($DR = 1.00$) at $FPR = 0.00$. On non-injected Credit Card fraud, PipeGuard attained a point detection rate of 0.884 to 0.930, whereas Great Expectations failed completely ($DR = 0.000$). The research has been accepted and presented at the ADCIS-2026 international conference.

*Keywords: Data Quality Observability, Cloud-Native ETL, Unsupervised Machine Learning, Isolation Forest, Population Stability Index, ADWIN, Dead Letter Queue, Apache Airflow.*

---

## 2. INTRODUCTION

Modern enterprise data architectures and data-centric AI systems rely extensively on cloud-native extract-transform-load (ETL) pipelines orchestrated by tools such as Apache Airflow. However, enterprise pipelines face severe challenges:

1. **The Silent Crisis of Data Quality Degradation:** As modern pipelines ingest gigabytes of distributed, heterogeneous data, anomalies such as schema drift, upstream API serialization faults, null spikes, and subtle multivariate distributional shifts frequently bypass traditional ingestion layers.
2. **Failure of Rule-Based Paradigms:** State-of-the-art open-source quality frameworks (e.g., Great Expectations, dbt tests, Deequ) rely on manually authored univariate boundary assertions (e.g., `expect_column_values_to_be_between`). These rules suffer from three fatal flaws:
   - High manual authoring overhead across hundreds of tables.
   - Complete blindness to multivariate inter-feature correlations.
   - High operational brittleness, triggering pipeline halts or failing silently when distributions naturally evolve.
3. **Need for Autonomous In-DAG Observability:** To prevent garbage-in, garbage-out contamination in downstream ML models and executive dashboards, there is an urgent need for an automated, zero-configuration, unsupervised observability gate that scores and quarantines corrupted data payloads in-flight without human intervention.

---

## 3. PROBLEM STATEMENT & OBJECTIVES

### Formal Mathematical Problem Formulation:
Let an ETL pipeline ingest a sequential stream of data batches $\mathcal{B} = \{B_1, B_2, \dots, B_t\}$, where each batch $B_t \in \mathbb{R}^{m \times d}$ consists of $m$ observations across $d$ heterogeneous features. A baseline historical reference window $W_{\text{ref}} \in \mathbb{R}^{n \times d}$ (where $n \gg m$, typically $n = 10,000$) characterizes verified normal operational behavior.

The research objective is to formulate an unsupervised scoring mapping:
$$S(B_t; W_{\text{ref}}) \to [0, 1]$$
that maps each incoming batch $B_t$ to an anomaly severity score without requiring ground-truth labels during execution.

Given calibrated decision thresholds, the system executes an automated quarantine routing function:
$$Q(B_t, S(B_t)) = \begin{cases}
T_{\text{silver}} & \text{if } S(B_t) < \tau_{\text{review}} \quad (\text{Clean Records}) \\
T_{\text{review}} & \text{if } \tau_{\text{review}} \le S(B_t) < \tau_{\text{high}} \quad (\text{DLQ Non-Blocking Review}) \\
T_{\text{highrisk}} & \text{if } S(B_t) \ge \tau_{\text{high}} \quad (\text{DLQ Quarantine \& Incident Alert})
\end{cases}$$

### Research Objectives (Phase-1):
- **Objective 1 (Foundational Gap Analysis):** Review 18+ papers, characterize empirical limitations of rule-based and ML systems, and formalize the research gap.
- **Objective 2 (Framework Design & Implementation):** Design PipeGuard as native Apache Airflow operators (`StructuralCheckOperator`, `SemanticCheckOperator`) with zero-configuration schema inference.
- **Objective 3 (Scoring & Quarantine Integration):** Formulate a multi-perspective composite anomaly score ($S_{\text{comp}}$) and implement a 3-tier Dead Letter Queue (DLQ) routing mechanism.
- **Objective 4 (Empirical Benchmarking & Validation):** Evaluate PipeGuard across four real-world production datasets against Great Expectations, performing rigorous ablation and sensitivity analyses.

---

## 4. METHODOLOGY & MATHEMATICAL FORMULATION

PipeGuard operates as an in-line gatekeeper inside Apache Airflow DAGs via a dual-stage architecture:

```
[Raw Ingestion]
       │
       ▼
[Stage 1: StructuralCheckOperator] ──(Dynamic Nulls: μ + 2σ)──> XCom (S_struct)
       │
       ▼
[Stage 2: SemanticCheckOperator] ────(Isolation Forest + PSI + ADWIN)
       │
       ▼
[Composite Scoring: S_comp] ─────────(Weighted Linear Synthesis)
       │
       ├─── S < 0.40  ───────────────> [silver.clean_records] (Passed Downstream)
       ├─── 0.40 ≤ S < 0.70 ─────────> [dlq.review] (Slack Notification)
       └─── S ≥ 0.70  ───────────────> [dlq.high_risk] (PagerDuty Incident / Quarantined)
```

### Stage 1: Structural Quality Validation
Infers dynamic column null thresholds without hardcoding:
$$\theta_{\text{null}}(j) = \mu_{\text{null}}(j) + 2\sigma_{\text{null}}(j)$$
$$S_{\text{struct}} = 0.60 \cdot P_{\text{null}} + 0.30 \cdot P_{\text{schema}} + 0.10 \cdot P_{\text{format}}$$

### Stage 2: Semantic Machine Learning Ensemble
1. **Multivariate Anomaly Detection (Isolation Forest):**
   Isolates anomalies in recursive binary partitions. Path length $h(x)$ across $t$ trees yields anomaly score:
   $$s(x, n) = 2^{-\frac{\mathbb{E}(h(x))}{c(n)}}, \quad \text{where } c(n) = 2\left(\ln(n-1) + 0.5772156649\right) - \frac{2(n-1)}{n}$$
2. **Distributional Drift Detection (Population Stability Index - PSI):**
   Divides continuous features into 5 reference quantile bins $B_k$:
   $$PSI_j = \sum_{k=1}^5 \left( \text{Actual}_k - \text{Expected}_k \right) \cdot \ln\left(\frac{\text{Actual}_k}{\text{Expected}_k}\right), \quad S_{\text{PSI}} = \frac{1}{d} \sum_{j=1}^d \mathbb{I}(PSI_j > 0.20)$$
3. **Streaming Concept Drift (ADWIN):**
   Maintains dynamic sliding window $W$. Cuts window and flags drift when $|\hat{\mu}_{W_0} - \hat{\mu}_{W_1}| \ge \epsilon_{\text{cut}}$:
   $$\epsilon_{\text{cut}} = \sqrt{\frac{1}{2m} \cdot \ln\left(\frac{4}{\delta}\right)}, \quad m = \left(\frac{1}{|W_0|} + \frac{1}{|W_1|}\right)^{-1}$$

### Composite Risk Scoring Formulation:
The individual detectors are synthesized into a bounded composite score:
$$S_{\text{comp}} = 0.35 \cdot S_{\text{struct}} + 0.35 \cdot S_{\text{IF}} + 0.20 \cdot S_{\text{PSI}} + 0.10 \cdot S_{\text{ADWIN}}$$

---

## 5. RESULTS, CONCLUSION & PHASE-2 ROADMAP

### Empirical Findings:
- **Baseline Comparison vs Great Expectations (Figure 2):**
  - **Credit Card Fraud (Real Multivariate):** PipeGuard achieved $DR = 0.884$ (5% fraud) and $DR = 0.930$ (10% fraud). Great Expectations failed completely with $DR = 0.000$ (rules cannot detect multidimensional correlation shifts).
  - **Streaming NYC Taxi (3.06M rows):** PipeGuard achieved $DR = 1.000$ ($MTTD = 1.0$ batch); Great Expectations achieved $0.909$.
  - **Server Machine Dataset (SMD):** PipeGuard achieved $DR = 0.664$ vs Great Expectations $0.536$.
  - **Batch-Level Quarantine:** PipeGuard attained $100\%$ batch quarantine ($DR = 1.00$) at $FPR = 0.00$ ($\tau = 0.28$).
- **60-Run Ablation Study (Figure 3):** Established that Stage 1 alone is blind to numerical drift ($DR = 0.000$), while Isolation Forest alone yields 25% false alarms on SMD. Only the full composite framework guarantees robust detection.

### Conclusion & Academic Validation:
All four Phase-1 dissertation objectives have been successfully completed. The research was accepted and presented at the **ADCIS-2026 International Conference**, earning an official Certificate of Presentation.

### Phase-2 Technical Roadmap:
1. Dynamic Adaptive Score Weighting (Entropy / Reinforcement Learning bandit replacing static weights).
2. Automated Root-Cause Attribution via SHAP values to identify exact anomalous columns.
3. Distributed PySpark Airflow Operator execution for enterprise horizontal scaling.
4. Production Cloud Deployment (AWS MWAA / GCP Cloud Composer).
