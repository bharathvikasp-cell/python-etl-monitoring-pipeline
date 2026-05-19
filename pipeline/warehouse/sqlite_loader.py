import sqlite3

from pipeline.core.models import OrderRecord


SCHEMA = """
CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    amount REAL NOT NULL,
    status TEXT NOT NULL,
    region TEXT NOT NULL,
    ordered_at TEXT NOT NULL
);
"""


def load_orders(db_path: str, orders: list[OrderRecord]) -> int:
    with sqlite3.connect(db_path) as conn:
        conn.execute(SCHEMA)
        conn.executemany(
            """
            INSERT OR REPLACE INTO orders(order_id, customer_id, amount, status, region, ordered_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    order.order_id,
                    order.customer_id,
                    order.amount,
                    order.status,
                    order.region,
                    order.ordered_at.isoformat(),
                )
                for order in orders
            ],
        )
        return conn.total_changes
