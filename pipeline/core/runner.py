from collections import Counter
from dataclasses import asdict
import csv
import json
from pathlib import Path

from pipeline.core.models import PipelineMetrics, ValidationError
from pipeline.io.csv_reader import read_csv
from pipeline.validation.orders import validate_orders
from pipeline.warehouse.sqlite_loader import load_orders


def run_pipeline(input_path: str, db_path: str, metrics_path: str, quarantine_dir: str = "data/quarantine") -> PipelineMetrics:
    rows = read_csv(input_path)
    valid_orders, errors = validate_orders(rows)
    loaded = load_orders(db_path, valid_orders)

    metrics = PipelineMetrics(
        source_file=input_path,
        rows_read=len(rows),
        rows_loaded=loaded,
        rows_quarantined=len({error.row_number for error in errors}),
        total_revenue=round(sum(order.amount for order in valid_orders if order.status == "paid"), 2),
        status_counts=dict(Counter(order.status for order in valid_orders)),
        region_counts=dict(Counter(order.region for order in valid_orders)),
        validation_errors=errors,
    )

    _write_quarantine(errors, quarantine_dir)
    _write_metrics(metrics, metrics_path)
    return metrics


def _write_metrics(metrics: PipelineMetrics, metrics_path: str) -> None:
    Path(metrics_path).parent.mkdir(parents=True, exist_ok=True)
    with open(metrics_path, "w", encoding="utf-8") as file:
        json.dump(asdict(metrics), file, indent=2, default=str)


def _write_quarantine(errors: list[ValidationError], quarantine_dir: str) -> None:
    if not errors:
        return
    Path(quarantine_dir).mkdir(parents=True, exist_ok=True)
    path = Path(quarantine_dir) / "invalid_orders.csv"
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["row_number", "field", "message", "raw_row"])
        writer.writeheader()
        for error in errors:
            writer.writerow(
                {
                    "row_number": error.row_number,
                    "field": error.field,
                    "message": error.message,
                    "raw_row": error.raw_row,
                }
            )
