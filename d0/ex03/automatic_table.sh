
#!/usr/bin/env bash
# Create one PostgreSQL table per CSV file in customer/
# Run from anywhere: bash ex03/automatic_table.sh

set -e

cd "$(dirname "$0")"

export PGPASSWORD=mysecretpassword

PSQL="psql -h localhost -U zserobia -d piscineds -v ON_ERROR_STOP=1"

for csv in customer/*.csv; do
    [ -f "$csv" ] || continue

    table=$(basename "$csv" .csv)

    $PSQL <<SQL
DROP TABLE IF EXISTS ${table};

CREATE TABLE ${table} (
    event_time TIMESTAMPTZ,
    event_type VARCHAR(50),
    product_id INTEGER,
    price NUMERIC(10, 2),
    user_id BIGINT,
    user_session UUID
);
SQL

    $PSQL -c "\copy ${table} FROM '${csv}' WITH (FORMAT csv, HEADER true)"

    echo "Table ${table} created and loaded"
done

unset PGPASSWORD
