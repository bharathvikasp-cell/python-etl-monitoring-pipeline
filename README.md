# Python ETL Monitoring Pipeline

Production-style batch ETL pipeline for validating order CSV files, quarantining bad rows, loading clean records into SQLite, and producing operational run metrics.

## Recruiter Scan

- Pure Python ETL pipeline with clean modular architecture
- CSV ingestion, schema validation, transformation, SQLite loading, quarantine workflow, and JSON metrics output
- CLI runner suitable for cron, Airflow, GitHub Actions, or internal automation
- Tests for validation and end-to-end pipeline behavior
- Demonstrates Python fundamentals, file processing, data validation, database loading, and operational observability

## Workflow

```mermaid
flowchart LR
    CSV["Order CSV"] --> Read["Read Rows"]
    Read --> Validate["Validate Schema + Business Rules"]
    Validate --> Clean["Clean Orders"]
    Validate --> Quarantine["Quarantine Invalid Rows"]
    Clean --> SQLite[("SQLite Warehouse")]
    Clean --> Metrics["JSON Run Metrics"]
```

## Run Locally

```bash
python3 -m pip install pytest==8.3.4
make test
make run
```

Example command:

```bash
python3 -m pipeline.cli run \
  --input data/input/orders.csv \
  --db warehouse.db \
  --metrics data/processed/metrics.json
```

## Output Metrics

```json
{
  "rows_read": 5,
  "rows_loaded": 4,
  "rows_quarantined": 1,
  "total_revenue": 345.9,
  "status_counts": {
    "paid": 2,
    "pending": 1,
    "refunded": 1
  }
}
```

## Why This Project Matters

Entry-level Python roles often involve automation, reporting, data cleanup, file processing, and operational workflows. This project proves practical Python ability without depending on a large framework.

## Future Enhancements

- PostgreSQL warehouse target
- Great Expectations validation checks
- Email/Slack alerting on failed runs
- Airflow DAG wrapper
- Incremental load checkpoints
- Prometheus metrics exporter
