# PipeGuard

PipeGuard is a data-quality gate for batch ETL pipelines. It profiles a reference window, evaluates incoming batches for structural violations and statistical drift, and records a risk score and routing tier for each run.

## Features

- **Structural validation** checks for missing columns, unexpected null rates, and selected format violations.
- **Anomaly and drift scoring** combines Isolation Forest, Population Stability Index (PSI), and ADWIN on numeric signals.
- **Risk classification** assigns each batch a clean, review, or high-risk tier.
- **Audit and monitoring** records run scores in PostgreSQL, exposes score history in Grafana, and materializes tier-specific score tables with dbt.

## Architecture

```text
CSV or Parquet → Airflow structural check → Airflow semantic check
                                                    │
                                                    ▼
                                       PostgreSQL score history
                                           │             │
                                          dbt          Grafana
```

The Airflow DAG passes the structural score to the semantic task through XCom. The composite score weights structural validation and Isolation Forest at 0.35 each, PSI at 0.20, and ADWIN at 0.10. The checked-in operator uses the following routing policy.

| Composite score | Tier |
| --- | --- |
| Below 0.40 | Clean |
| 0.40 to below 0.70 | Review |
| 0.70 and above | High risk |

The dbt models materialize **run score records**. Moving raw batch rows into separate storage requires an additional routing step.

## Quick start

### Explore the browser demo

Open the [PipeGuard demo](https://github.com/RenoX23/pipeguard/blob/feature/paper/research/ppt/PipeGuard_Demo.html) as a local HTML file to explore the pipeline and benchmark views. It uses embedded research data. To run the React source, check out `feature/paper` and run:

```bash
cd research/ppt/pipeguard-demo
npm ci
npm run dev
```

### Start the local stack

Install Docker with the Compose plugin. Place the example input at `data/raw/nyc_taxi_jan2023.parquet` before running the NYC Taxi DAG. Raw datasets are excluded from Git.

```bash
docker compose -f infra/docker-compose.yml run --rm airflow-init
docker compose -f infra/docker-compose.yml up -d postgres airflow-webserver airflow-scheduler grafana prometheus
```

| Service | Local URL |
| --- | --- |
| Airflow | http://localhost:8080 |
| Grafana | http://localhost:3000 |
| Prometheus | http://localhost:9090 |

Open Airflow to inspect the manually triggered `pipeguard_main` DAG. The Compose configuration is intended for local development. The current semantic task passes an obsolete `ks_alpha` argument to the PSI detector, which blocks completion of the example DAG until the call is aligned with the detector signature. The dbt project runs separately with a PostgreSQL profile named `dbt_pipeguard`.

## Development

Run the structural operator tests from the repository root with Python 3.12:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest tests/ -q
```

| Path | Purpose |
| --- | --- |
| [dags/](dags/), [operators/](operators/), [detectors/](detectors/) | Orchestration, validation, and anomaly scoring |
| [infra/](infra/), [dbt_pipeguard/](dbt_pipeguard/), [monitoring/](monitoring/) | Local services, score models, and dashboards |
| [tests/](tests/) | Structural operator unit tests |
| [experiments/](experiments/) | Benchmark scripts and recorded results |

## Evaluation

Research experiments cover NYC Taxi, Credit Card Fraud, Server Machine Dataset, and UCI Adult Census, including controlled anomaly injection, stream replay, and component ablation. The scripts and [saved results](experiments/results/) describe the unit of evaluation and detector settings for each run. The extended [research assets](https://github.com/RenoX23/pipeguard/tree/feature/paper/research) are available on `feature/paper`.
