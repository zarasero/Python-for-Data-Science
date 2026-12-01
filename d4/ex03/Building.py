import psycopg2
import matplotlib.pyplot as plt
import pandas as pd

conn = psycopg2.connect(
    host="localhost",
    database="piscineds",
    user="zserobia",
    password="mysecretpassword",
)

customers = pd.read_sql_query(
    """
    SELECT user_id, COUNT(*) AS frequency, SUM(price) AS monetary
    FROM customers
    WHERE event_type = 'purchase'
    GROUP BY user_id
    """,
    conn,
)
conn.close()

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].hist(
    customers["frequency"],
    bins=[0, 10, 20, 30, 40, 50],
    color="#a6c0e0",
    rwidth=0.9,
    edgecolor="white",
    linewidth=0.6,
)
axes[0].set_xlabel("frequency")
axes[0].set_ylabel("customers")
axes[0].set_xlim(0, 45)

axes[1].hist(
    customers["monetary"],
    bins=[0, 50, 100, 150, 200, 250],
    color="#a6c0e0",
    rwidth=0.9,
    edgecolor="white",
    linewidth=0.6,
)
axes[1].set_xlabel("monetary value in \u20b3")
axes[1].set_ylabel("customers")
axes[1].set_xlim(0, 250)

plt.tight_layout()
plt.show()