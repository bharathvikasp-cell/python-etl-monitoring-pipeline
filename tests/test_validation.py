from pipeline.validation.orders import validate_orders


def test_validate_orders_accepts_clean_rows():
    valid, errors = validate_orders(
        [
            {
                "order_id": "1001",
                "customer_id": "C1",
                "amount": "125.50",
                "status": "paid",
                "region": "south",
                "ordered_at": "2026-05-19T10:00:00",
            }
        ]
    )

    assert len(valid) == 1
    assert errors == []


def test_validate_orders_rejects_bad_rows():
    valid, errors = validate_orders(
        [
            {
                "order_id": "",
                "customer_id": "C1",
                "amount": "-5",
                "status": "unknown",
                "region": "south",
                "ordered_at": "bad-date",
            }
        ]
    )

    assert valid == []
    assert len(errors) == 4
