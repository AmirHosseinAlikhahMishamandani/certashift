"""Smoke test the example SQL on a fixed synthetic SQLite database."""

import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "examples" / "refunds"


def main() -> None:
    with sqlite3.connect(":memory:") as db:
        db.executescript(
            """
            CREATE TABLE transactions(id INTEGER PRIMARY KEY, amount INTEGER NOT NULL);
            CREATE TABLE refunds(transaction_id INTEGER, amount INTEGER, approved INTEGER);
            CREATE TABLE duplicate_keys(transaction_id INTEGER);
            INSERT INTO transactions VALUES (1, 10000);
            INSERT INTO refunds VALUES (1, 1000, 1), (1, 500, 0);
            INSERT INTO duplicate_keys VALUES (1), (1);
            """
        )
        expected = {"original": 10000, "safe": 9000, "faulty": 8000}
        for name, expected_revenue in expected.items():
            sql = (FIXTURE / f"{name}.sql").read_text(encoding="utf-8")
            actual = db.execute(sql).fetchone()[0]
            if actual != expected_revenue:
                raise AssertionError(f"{name}: expected {expected_revenue}, got {actual}")
            print(f"{name}: {actual} (expected {expected_revenue})")


if __name__ == "__main__":
    main()
