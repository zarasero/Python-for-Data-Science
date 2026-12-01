
-- Create items table

DROP TABLE IF EXISTS items;

CREATE TABLE items (
    product_id BIGINT,
    category_id BIGINT,
    category_code VARCHAR(255),
    brand VARCHAR(255)
);

-- Import data from CSV

\copy items FROM 'item/item.csv' WITH (FORMAT csv, HEADER true, NULL '');

-- Check imported data

SELECT COUNT(*) FROM items;

SELECT * FROM items LIMIT 5;
