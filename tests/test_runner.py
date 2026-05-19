import csv
import json

from pipeline.core.runner import run_pipeline


def test_run_pipeline_loads_valid_rows_and_writes_metrics(tmp_path):
    input_path = tmp_path / "orders.csv"
    db_path = tmp_path / "warehouse.db"
    metrics_path = tmp_path / "metrics.json"
    quarantine_dir = tmp_path / "quarantine"

    with open(input_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["order_id", "customer_id", "amount", "status", "region", "ordered_at"])
        writer.writeheader()
        writer.writerow({"order_id": "1001", "customer_id": "C1", "amount": "99.99", "status": "paid", "region": "east", "ordered_at": "2026-05-19T10:00:00"})
        writer.writerow({"order_id": "1002", "customer_id": "C2", "amount": "", "status": "paid", "region": "west", "ordered_at": "2026-05-19T11:00:00"})

    metrics = run_pipeline(str(input_path), str(db_path), str(metrics_path), str(quarantine_dir))

    assert metrics.rows_read == 2
    assert metrics.rows_loaded == 1
    assert metrics.rows_quarantined == 1
    assert metrics.total_revenue == 99.99
    assert metrics_path.exists()
    assert (quarantine_dir / "invalid_orders.csv").exists()
    assert json.loads(metrics_path.read_text())["rows_loaded"] == 1
