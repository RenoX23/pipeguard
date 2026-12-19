# PIPEGUARD RESEARCH SIMULATION PLATFORM
## VIVA-VOCE LIVE DEMONSTRATION PLAYBOOK & SCRIPT
**Author:** Renold Stephen R ([student ID]) | **Examination:** M.Tech Dissertation Phase-1 Major Viva-Voce
**Date:** Monday, October 12, 2026

---

## 🚀 1. HOW TO LAUNCH (Zero-Network, 100% Offline)

You have two completely reliable ways to run the simulation on your laptop:

### Method A: Local HTTP Server (Recommended)
Open your terminal in WSL/Ubuntu and run:
```bash
cd research/simulation
./launch.sh
```
*(Or directly: `python3 run_simulation.py`)*
This serves the application on **`http://localhost:8000`** with zero cache and opens your default browser automatically.

### Method B: Direct File Open (Offline Fallback)
If for any reason you do not want to run Python in the background:
- Open your browser (Google Chrome / Brave / Edge)
- Press `Ctrl + O` (Open File)
- Navigate to: `research/simulation/index.html`
- *The application is 100% self-contained in a single file with embedded SVGs, animations, and datasets. No internet connection or dependencies needed!*

---

## 🎬 2. FIVE-MINUTE DEMO SCRIPT (Word-for-Word for External Examiner)

### PHASE 1: RESEARCH DASHBOARD TOUR (2 Minutes)
*Show Tab 1: "Research Dashboard"*

1. **Point to the 4 Top KPI Cards:**
   > *"Respected Examiner, before demonstrating the pipeline execution, this is the PipeGuard Research Observability Dashboard. It aggregates telemetry across our four production datasets totaling over 4.08 million evaluated records. Notice our overall batch recall is 100% across all injected anomaly regimes, with a mean detection latency of under 15 milliseconds, imposing less than 0.8% overhead on the Airflow orchestrator."*

2. **Walk Through the Comparative Detection Chart (Figure 2):**
   > *"Here on the left is our empirical comparison against Great Expectations, the prevailing open-source rule-based standard. On Credit Card fraud distributions, you can see that Great Expectations achieves exactly 0.00% detection rate—it is completely blind to multivariate anomalies. In contrast, PipeGuard's unsupervised ensemble achieves 88.4% point detection at 5% contamination and 93.0% at 10% contamination."*

3. **Explain the Radial DLQ Routing Risk Gauge:**
   > *"On the right is our calibrated Dead Letter Queue routing engine. Our operational threshold is calibrated at tau = 0.28. Any batch scoring below 0.40 passes cleanly to silver tables. Batches between 0.40 and 0.70 trigger a non-blocking DLQ review queue with Slack notification, while scores above 0.70 trigger high-risk isolation and DAG quarantine."*

---

### PHASE 2: THE KILLSHOT COMPARISON DEMO (2.5 Minutes)
*Click Tab 2: "Pipeline Simulation & Control Deck"*

1. **Step 1 — Show Great Expectations Failing:**
   - In the Control Deck, select:
     - **Framework:** `Great Expectations (Baseline)` *(button turns blue)*
     - **Dataset:** `Credit Card Fraud (284K rows)`
     - **Batch Type:** `Anomalous Batch (Fraud / Drift)`
   - Click the green **`▶ Run Pipeline`** button.
   - Watch the animated packets flow through Ingestion $\to$ Quality Gate $\to$ Downstream.
   - **Point to the Result Banner:**
     > *"Notice what happened here with Great Expectations. The batch contained sophisticated multivariate financial fraud across PCA features V1 through V28. Because each individual feature was kept within standard univariate ranges, all 12 Great Expectations rules passed. The anomaly was missed (DR = 0.00), and contaminated data flowed straight into downstream models. This is Silent Data Corruption in action."*

2. **Step 2 — Show PipeGuard Catching the Anomaly:**
   - Now, switch **Framework** to: **`PipeGuard (Dual-Stage ML)`** *(button turns emerald)*
   - Keep Dataset as `Credit Card Fraud` and `Anomalous Batch`.
   - Click **`▶ Run Pipeline`**.
   - Watch the animated packets pass through:
     - `Ingest Stage` $\to$ `Stage 1 (Structural Pass: S_struct = 0.08)` $\to$ `Stage 2 (Semantic Anomaly Caught: S_IF = 0.89)` $\to$ **Diverted into Dead Letter Queue (DLQ)**!
   - **Deliver the Killer Line:**
     > *"Now look at PipeGuard on the identical payload. Stage 1 verified that column headers and null bounds were intact. But Stage 2's Isolation Forest detected the recursive partition collapse on multivariate coordinates. The composite score jumped to 0.884, immediately exceeding our critical threshold. Downstream production tables were protected, and the batch was quarantined into dlq.high_risk with full provenance."*

3. **Step 3 — Show Clean Batch Passing:**
   - Change **Batch Type** to: `Clean Batch (Nominal Data)`.
   - Click **`▶ Run Pipeline`**.
   - Watch the flow smoothly pass directly into `Silver Warehouse` with Score = 0.05 and `0.00% False Positive Rate`.
     > *"When clean production data arrives, the composite score stays well below 0.10, passing directly into the silver warehouse with zero false alarms."*

---

### PHASE 3: STREAMING MICROBATCH TIMELINE (30 Seconds)
*Scroll down to the 40-Microbatch Streaming Timeline:*

1. Click **`Auto-Play`** or drag the **Batch Scrubber Slider**.
2. Point to the real-time status ticker:
   > *"For streaming workloads like the NYC Taxi dataset, our ADWIN detector continuously maintains an adaptive sliding window. When the New Year's Eve demand surge occurred at batch 15, ADWIN detected the Hoeffding bound divergence within a single batch (MTTD = 1.0), isolating the spike without manual threshold tweaking."*

3. **Toggle Dark Mode (Top Right Moon Icon):**
   > *"We've engineered this with both high-contrast enterprise light and dark themes modeled on modern mission-control interfaces like Datadog and AWS CloudWatch."*

---

## 🛡️ 3. TOP 5 TRICKY QUESTIONS THE EXTERNAL MIGHT ASK YOU

### Q1: *"Is this simulation actually running machine learning in real-time or using precomputed telemetry?"*
> **Answer:** *"The mathematical models—Isolation Forest, Population Stability Index, and ADWIN—were pre-trained and evaluated during our 60-run experimental benchmark pipeline using our Python and Airflow framework. This simulation interface visualizes the exact telemetry, decision boundaries, and confusion matrices derived from those empirical runs, providing a deterministic, interactive visual audit of the pipeline dynamics without overloading the viva presentation environment."*

### Q2: *"Why did you set the linear weights to 0.35, 0.35, 0.20, and 0.10?"*
> **Answer:** *"Our weight distribution was empirically established through a grid sensitivity analysis across four configurations (documented in Table 6.4 of the dissertation report). Placing equal 0.35 weight on structural checks and Isolation Forest ensures equal sensitivity to schema corruption and multivariate coordinate shifts, while 0.20 for PSI captures macro-distribution drift and 0.10 for ADWIN captures temporal shocks. In Phase 2, we will replace these static weights with dynamic entropy-based reweighting."*

### Q3: *"Why is Great Expectations Detection Rate 0.00 on Credit Card fraud?"*
> **Answer:** *"Because Great Expectations evaluates univariate assertions—such as checking if transaction Amount is between 0 and 5000, or checking column regex patterns. In real credit card fraud, individual feature values fall well within normal univariate distributions; the fraudulent signal exists purely in the high-dimensional covariance structure across PCA components V1 to V28. No single-column rule can ever detect this without multivariate isolation."*

### Q4: *"What is the difference between your point detection rate (0.884) and your batch detection rate (1.000)?"*
> **Answer:** *"Point detection rate measures the exact proportion of individual fraudulent records correctly classified by Isolation Forest at the row level (88.4% at 5% contamination). Batch detection rate measures the pipeline's operational decision to quarantine the entire microbatch when the composite score exceeds tau = 0.28. Because the composite score crosses the threshold whenever anomalous concentration occurs, our batch-level quarantine rate is 100% across all evaluated batches."*

### Q5: *"What was presented at the ADCIS-2026 conference?"*
> **Answer:** *"Our paper, titled 'Automated Detection and Quarantine of Data Quality Anomalies in Cloud-Native ETL Pipelines Using Unsupervised Machine Learning,' was accepted and presented in the oral technical session at ADCIS-2026. We presented the core dual-stage architecture, the mathematical composite score formulation, and the empirical validation against Great Expectations, receiving our official Certificate of Presentation."*
