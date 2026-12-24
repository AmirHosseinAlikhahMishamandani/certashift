SELECT SUM(t.amount - COALESCE(r.refund, 0)) AS revenue
FROM transactions t
LEFT JOIN (
    SELECT transaction_id, SUM(amount) AS refund
    FROM refunds
    WHERE approved = 1
    GROUP BY transaction_id
) r ON t.id = r.transaction_id;
