# ADCIS-2026 MANUSCRIPT DEFENSE & PREPARATION CHECKLIST
## "Automated Detection and Quarantine of Data Quality Anomalies in Cloud-Native ETL Pipelines Using Unsupervised Machine Learning"
**Candidate:** Renold Stephen R ([student ID]) | CHRIST (Deemed to be University), Bangalore  
**Target:** Conference Session Chairs, Reviewers & Examiners  

---

## 1. THE CRITICAL DISTINCTION: BATCH-LEVEL VS RECORD-LEVEL METRICS

Reviewers who look at your tables and confusion matrices will try to catch you on this distinction:

- **What PipeGuard Does at Record Level:**  
  Stage 2 (Isolation Forest) evaluates individual record anomaly scores $s(x)$. In noisy distributed telemetry (like SMD with 708K records), raw sensor noise causes record-level false positives if taken in isolation.
- **What PipeGuard Does at Batch / Pipeline Level:**  
  PipeGuard aggregates structural checks, Isolation Forest contamination, KS-Test/PSI divergence, and ADWIN streaming drift into the **Composite Batch Score ($S_{\text{composite}}$)**.
- **The Defense Formulation:**  
  *"In production ETL, downstream models and tables are ingested in micro-batches or scheduled windows. A single noisy telemetry point should not crash a pipeline, but a systemic distribution shift or null surge must trigger a quarantine. PipeGuard uses record-level signals to compute a batch-level risk score, which achieves 100% batch quarantine recall at 0% false alarms on clean production data."*

---

## 2. MATHEMATICAL FORMULAS YOU MUST BE ABLE TO RECITE

Reviewers will test whether you truly wrote the paper or just ran libraries. Know these 4 formulas:

### A. Composite Risk Scoring Formula
$$S_{\text{composite}} = 0.35 \cdot S_{\text{structural}} + 0.35 \cdot S_{\text{IF}} + 0.20 \cdot S_{\text{PSI}} + 0.10 \cdot S_{\text{ADWIN}}$$
- **Threshold:** $\tau = 0.28$ (Calibrated via sensitivity analysis across $[0.25, 0.32]$).
- **Risk Tiers:** Pass ($<0.28$), Warning Quarantine ($0.28 - 0.50$), Critical Halt ($\ge 0.50$).

### B. Population Stability Index (PSI)
$$PSI = \sum_{i=1}^{k} \Big( \text{Actual}_i\% - \text{Expected}_i\% \Big) \times \ln\left( \frac{\text{Actual}_i\%}{\text{Expected}_i\%} \right)$$
- **Standard Thresholds:**  
  - $PSI < 0.10$: No significant distribution change (Clean).  
  - $0.10 \le PSI < 0.25$: Moderate distribution shift (Warning).  
  - $PSI \ge 0.25$: Significant population shift (Action required).

### C. Isolation Forest Anomaly Scoring
$$s(x, n) = 2^{ -\frac{E(h(x))}{c(n)} }$$
Where average path length normalization factor $c(n)$ is:
$$c(n) = 2 \ln(n - 1) + 0.5772156649\ (\text{Euler-Mascheroni constant}) - \frac{2(n - 1)}{n}$$
- If $E(h(x)) \to 0$, $s \to 1$ (Definite anomaly / short path).
- If $E(h(x)) \to n-1$, $s \to 0$ (Normal point / deep path).
- If $E(h(x)) \to c(n)$, $s \to 0.5$ (Indeterminate).

### D. ADWIN (Adaptive Windowing) Cut-off
ADWIN cuts window $W$ into $W_0$ and $W_1$ whenever difference in means $|\hat{\mu}_{W_0} - \hat{\mu}_{W_1}| \ge \epsilon_{\text{cut}}$, where:
$$\epsilon_{\text{cut}} = \sqrt{ \frac{1}{2m} \ln\left( \frac{4 |W|}{\delta} \right) }, \quad m = \frac{1}{\frac{1}{|W_0|} + \frac{1}{|W_1|}}$$
- Configured confidence parameter: $\delta = 0.002$.

---

## 3. EXPERIMENTAL SPECIFICATIONS (THE HARD NUMBERS)

Keep these exact hardware and software details ready:

| Parameter | Exact Value / Spec |
|---|---|
| **Programming Language** | Python 3.10 / 3.12 |
| **Pipeline Orchestrator** | Apache Airflow 2.9.0 |
| **Data Transformation** | dbt Core 1.8.0 |
| **Storage & Database** | PostgreSQL 15 (Metadata & Raw Scores) + Parquet (DLQ) |
| **Isolation Forest Config** | `n_estimators = 100`, `contamination = 'auto'`, `max_samples = 256` |
| **ADWIN Config** | River library implementation, $\delta = 0.002$ |
| **Random Seeds** | 42, 123, 456 (3 independent runs for all 60 ablation experiments) |
| **Compute Hardware** | Intel Core i7 / Xeon CPU, 16 GB RAM, Ubuntu Linux (No GPU required) |
| **Streaming Micro-Batch** | 40 batches, ~5,000 records/batch, anomaly window: Batches 25–34 |
| **Average Latency Overhead** | 0.32 seconds per 5,000-record batch |

---

## 4. ANOMALY INJECTION PROTOCOL (HOW YOU TESTED IT)

If asked: *"How did you generate or inject the anomalies?"*  
Answer with the exact 3 injection mechanisms from your code:

1. **Structural Anomaly Injection:**  
   - Null rate surges: Corrupted selected primary columns by artificially setting null rates up to 25% (normal baseline < 1%).
   - Schema type corruption: Injected string values into float fields, or dropped required primary identifier columns.
2. **Distribution / Covariate Shift Injection:**  
   - Gaussian mean shift: Shifted continuous features by $\mu \to \mu + 3\sigma$.
   - Scale perturbation: Multiplied feature standard deviation by $2.5\times$ to simulate variance explosion.
3. **Multivariate Spatial Anomalies:**  
   - PCA component perturbation in Credit Card Fraud: Subtly altered joint covariance between components $V_1 \dots V_{28}$ without exceeding individual univariate min/max bounds.

---

## 5. THREATS TO VALIDITY & KNOWN LIMITATIONS (PRE-EMPTIVE DEFENSE)

Every smart reviewer will ask: *"What are the limitations of PipeGuard?"*  
Never say "there are none". Acknowledge these 3 real engineering boundaries:

1. **Cold-Start Sensitivity:**  
   *Limitation:* Requires a clean baseline window (20 initial batches) to infer schema and fit initial Isolation Forest trees.  
   *Mitigation:* In enterprise deployment, this baseline is seeded from historical staging tables or initial historical audit dumps.
2. **Static Ensemble Weights:**  
   *Limitation:* The weights $(0.35, 0.35, 0.20, 0.10)$ were empirically calibrated across our 4 benchmarks.  
   *Mitigation:* As stated in Future Work, we are implementing Bayesian optimization and reinforcement learning for dynamic per-dataset auto-tuning.
3. **High Cardinality Categorical Data:**  
   *Limitation:* Isolation Forest operates primarily on continuous/numerical spaces; categorical features require Target Encoding or frequency hashing in Stage 1 before entering Stage 2.

---

## 6. CONFERENCE SESSION LOGISTICS & PRESENTER BIO

### A. Your 2-Sentence Presenter Bio (Paste in Google Meet chat or give to Session Chair):
> *"Renold Stephen R is an M.Tech Scholar in Computer Science and Engineering at CHRIST (Deemed to be University), Bangalore. His research focuses on cloud-native data engineering, automated data quality assurance, and applied unsupervised machine learning for streaming ETL pipelines."*

### B. Pre-Session Checklist:
- [ ] Camera-ready PDF of the manuscript open in background (`Pipeguard.pdf`).
- [ ] Presentation PPTX (`ADCIS_2026_PipeGuard_Presentation.pptx`) open in Slide Show mode.
- [ ] Export a backup PDF copy of the presentation in case Google Meet screen sharing lags.
- [ ] Interactive demo (`PipeGuard_Demo.html`) open in Chrome Tab 2.
- [ ] Smartphone stopwatch ready for the 11-minute timer.
