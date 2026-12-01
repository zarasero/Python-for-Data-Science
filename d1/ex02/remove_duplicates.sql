BEGIN;

CREATE TABLE customers_deduped AS
SELECT
    event_time,
    event_type,
    product_id,
    price,
    user_id,
    user_session
FROM (
    SELECT
        c.*,
        LAG(event_time) OVER (
            PARTITION BY
                event_type,
                product_id,
                price,
                user_id,
                user_session
            ORDER BY event_time, ctid
        ) AS prev_event_time
    FROM customers AS c
) AS dedup
WHERE prev_event_time IS NULL
   OR event_time > prev_event_time + INTERVAL '1 second';

DROP TABLE customers;
ALTER TABLE customers_deduped RENAME TO customers;

CREATE INDEX idx_customers_event_time
    ON customers (event_time);

COMMIT;