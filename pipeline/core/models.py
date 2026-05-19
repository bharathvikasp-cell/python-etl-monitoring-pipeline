from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class OrderRecord:
    order_id: str
    customer_id: str
    amount: float
    status: str
    region: str
    ordered_at: datetime


@dataclass(frozen=True)
class ValidationError:
    row_number: int
    field: str
    message: str
    raw_row: dict[str, str]


@dataclass(frozen=True)
class PipelineMetrics:
    source_file: str
    rows_read: int
    rows_loaded: int
    rows_quarantined: int
    total_revenue: float
    status_counts: dict[str, int]
    region_counts: dict[str, int]
    validation_errors: list[ValidationError]
