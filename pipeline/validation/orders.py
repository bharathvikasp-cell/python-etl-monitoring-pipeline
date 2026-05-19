from datetime import datetime

from pipeline.core.models import OrderRecord, ValidationError

ALLOWED_STATUSES = {"paid", "pending", "cancelled", "refunded"}


def validate_orders(rows: list[dict[str, str]]) -> tuple[list[OrderRecord], list[ValidationError]]:
    valid: list[OrderRecord] = []
    errors: list[ValidationError] = []

    for index, row in enumerate(rows, start=2):
        row_errors = _validate_row(index, row)
        if row_errors:
            errors.extend(row_errors)
            continue
        valid.append(
            OrderRecord(
                order_id=row["order_id"].strip(),
                customer_id=row["customer_id"].strip(),
                amount=float(row["amount"]),
                status=row["status"].strip().lower(),
                region=row["region"].strip().lower(),
                ordered_at=datetime.fromisoformat(row["ordered_at"].strip()),
            )
        )
    return valid, errors


def _validate_row(row_number: int, row: dict[str, str]) -> list[ValidationError]:
    errors: list[ValidationError] = []
    required = ["order_id", "customer_id", "amount", "status", "region", "ordered_at"]
    for field in required:
        if not row.get(field, "").strip():
            errors.append(ValidationError(row_number, field, "required field is missing", row))

    amount_value = row.get("amount", "").strip()
    if amount_value:
        try:
            amount = float(amount_value)
            if amount < 0:
                errors.append(ValidationError(row_number, "amount", "amount cannot be negative", row))
        except ValueError:
            errors.append(ValidationError(row_number, "amount", "amount must be numeric", row))

    status = row.get("status", "").strip().lower()
    if status and status not in ALLOWED_STATUSES:
        errors.append(ValidationError(row_number, "status", f"status must be one of {sorted(ALLOWED_STATUSES)}", row))

    try:
        if row.get("ordered_at", "").strip():
            datetime.fromisoformat(row["ordered_at"].strip())
    except ValueError:
        errors.append(ValidationError(row_number, "ordered_at", "ordered_at must be ISO-8601 format", row))

    return errors
