-- A duplicate refund join doubles the deduction without changing the base sum.
SELECT
    (SELECT SUM(amount) FROM transactions)
    - COALESCE(SUM(r.amount), 0) AS revenue
FROM refunds r
JOIN duplicate_keys d ON r.transaction_id = d.transaction_id
WHERE r.approved = 1;
