-- Run from ex03/:
-- psql -h localhost -U zserobia -d piscineds -f fusion.sql
--
-- One items row per product_id (item.csv repeats ids). LEFT JOIN keeps every
-- customer event, including products that are missing from items.

\set ON_ERROR_STOP on

CREATE INDEX IF NOT EXISTS idx_items_product_id ON items (product_id);

ANALYZE items;
ANALYZE customers;

CREATE TABLE customers_fusion AS
SELECT
    c.event_time,
    c.event_type,
    c.product_id,
    c.price,
    c.user_id,
    c.user_session,
    i.category_id,
    i.category_code,
    i.brand
FROM customers AS c
LEFT JOIN (
    SELECT DISTINCT ON (product_id)
        product_id,
        category_id,
        category_code,
        brand
    FROM items
    ORDER BY product_id
) AS i
    ON c.product_id = i.product_id;

DROP TABLE customers;

ALTER TABLE customers_fusion
RENAME TO customers;

CREATE INDEX idx_customers_event_time ON customers (event_time);

ANALYZE customers;