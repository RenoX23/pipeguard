# PipeGuard

**Automated detection and quarantine of data-quality anomalies in cloud-native ETL pipelines**

PipeGuard is an M.Tech Computer Science and Engineering dissertation project at CHRIST (Deemed to be University), Bangalore. It checks incoming batches before downstream transformation and records which signals contributed to each routing decision.

## Try the research demo

Check out the `feature/paper` branch and open [PipeGuard_Demo.html](https://github.com/RenoX23/pipeguard/blob/feature/paper/research/ppt/PipeGuard_Demo.html) from a local checkout in your browser. The demo presents the pipeline, dataset selector, streaming timeline, and benchmark results using embedded research data.

To run the React source locally with Node.js and npm:

```bash
git switch feature/paper
cd research/ppt/pipeguard-demo
npm ci
npm run dev
```

Open the URL printed by Vite. A separate [Phase 1 simulation](https://github.com/RenoX23/pipeguard/blob/feature/paper/research/simulation/index.html) and an [interactive Phase 2 proposal](https://github.com/RenoX23/pipeguard/blob/feature/paper/research/phase2_pitch/index.html) are also included.

## How the prototype works

```text
Raw batch and reference data
    → Structural validation
    → Isolation Forest, PSI, and ADWIN
    → Composite score and risk tier
    → PostgreSQL score history
    → dbt clean, review, and high-risk score tables
```

The structural stage infers column and null-rate expectations from reference data. The semantic stage combines that evidence with multivariate anomaly scores, population drift, and drift in a selected numeric series. The existing Airflow DAG demonstrates orchestration with NYC Taxi data. Grafana panels read the score history from PostgreSQL.

The current dbt models materialize **score metadata by tier**. Routing the batch payload itself to clean output or quarantine is part of Phase 2. The current Airflow semantic task also needs its PSI detector call aligned with the detector's updated constructor before an end-to-end rerun.

## Phase 2 deliverables

The first deliverable is a **deployed dashboard that executes the real scoring workflow**, with a local build of the same app for the viva. Implementation will live under `deliverables/phase2/`. Vercel Hobby is the proposed deployment target, pending a build and runtime check with the Python dependencies.

| Feature | Planned workflow |
| --- | --- |
| Batch selection and uploads | Select a sample from NYC Taxi, Credit Card Fraud, Server Machine Dataset, or UCI Adult Census. Upload a reference CSV and a candidate CSV to evaluate new data. |
| Live pipeline view | Follow ingestion, structural validation, detector scoring, and routing using events from the current run. |
| Quarantine and explanation | Inspect the quarantined batch and the evidence behind the decision. Rerun a corrected batch while retaining the original run in the audit history. |
| Airflow and dbt integration | Run the same engine from an Airflow DAG and pass accepted batch records into downstream dbt transformations. |

The wider Phase 2 proposal also covers a reusable Airflow provider and an MCP interface for quarantine diagnosis.

## Research and dissertation

The research compares PipeGuard with a configured Great Expectations baseline and includes batch experiments, labeled record-level evaluation, streaming replay, and ablation. Consult the relevant script and results file together. The evaluations use different thresholds, units of measurement, and detector configurations.

The paper was presented at ADCIS 2026. Proceedings publication and indexing are pending.

| Path | Contents |
| --- | --- |
| [dags/](dags/), [operators/](operators/), [detectors/](detectors/) | Airflow workflow, structural validation, and scoring components |
| [infra/](infra/), [dbt_pipeguard/](dbt_pipeguard/), [monitoring/](monitoring/) | Docker Compose, database setup, dbt models, and monitoring |
| [experiments/](experiments/) | Benchmarks, ablation scripts, streaming replay, and saved results |
| [research/paper/](https://github.com/RenoX23/pipeguard/tree/feature/paper/research/paper/) | Research figures and figure generator |
| [research/ppt/](https://github.com/RenoX23/pipeguard/tree/feature/paper/research/ppt/) | Review and conference source files, report builders, and React demo |

Run presentation generators from the repository root so their figure paths resolve. The CHRIST template-based builder requires a local copy of `research/ppt/Dessertation Presentation - First Review.pptx` and writes a separate preview deck. Raw datasets, publication paperwork, original Office files, credentials, and private working copies stay local.
