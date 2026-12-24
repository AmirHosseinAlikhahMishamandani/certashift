# Synthetic refund fixture

Original: ¥10,000. Approved refund: ¥1,000. An unapproved ¥500 refund must be ignored. The safe query returns ¥9,000; the intentionally faulty query returns ¥8,000 because of duplicate join keys.

Run `python3 scripts/check_fixtures.py` from the repository root. This tests three known queries in an in-memory SQLite database; it is not SQL equivalence proof or arbitrary SQL support. The Lean proof models one transaction, not these SQL queries. There is no verified SQL-to-Lean translation yet.
