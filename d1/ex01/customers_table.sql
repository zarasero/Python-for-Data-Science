BEGIN;

DROP TABLE IF EXISTS customers;

DO $$
DECLARE
    t_name TEXT;
BEGIN
    CREATE TABLE customers (
        event_time TIMESTAMPTZ,
        event_type VARCHAR(50),
        product_id INTEGER,
        price NUMERIC(10, 2),
        user_id BIGINT,
        user_session UUID
    );

    FOR t_name IN
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
          AND table_type = 'BASE TABLE'
          AND table_name LIKE 'data_202_%'
        ORDER BY table_name
    LOOP
        EXECUTE FORMAT(
            'INSERT INTO customers SELECT * FROM %I',
            t_name
        );
    END LOOP;
END $$;

CREATE INDEX idx_customers_event_time
ON customers (event_time);

COMMIT;