DROP TABLE IF EXISTS data_2022_dec;

CREATE TABLE data_2022_dec (
    event_time TIMESTAMPTZ,
    event_type VARCHAR(50),
    product_id INTEGER,
    price NUMERIC(10, 2),
    user_id BIGINT,
    user_session UUID
);

\COPY data_2022_dec FROM 'customer/data_2022_dec.csv' WITH (FORMAT CSV, HEADER TRUE);

SELECT COUNT(*) FROM data_2022_dec;

SELECT * FROM data_2022_dec LIMIT 5;
