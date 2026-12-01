import psycopg2
import matplotlib.pyplot as plt
import pandas as pd

conn = psycopg2.connect(
    host="localhost",
    database="piscineds",
    user="zserobia",
    password="mysecretpassword",
)

query = """
SELECT
    event_time::date AS day,
    COUNT(DISTINCT user_id) AS customers,
    SUM(price) AS sales
FROM customers
WHERE event_type = 'purchase'
  AND event_time >= '2022-10-01'
  AND event_time < '2023-02-01'
GROUP BY event_time::date
ORDER BY day
"""
daily = pd.read_sql_query(query, conn)
conn.close()

daily["day"] = pd.to_datetime(daily["day"])
daily["month"] = daily["day"].dt.to_period("M")

plt.style.use("seaborn-v0_8-whitegrid")

# 1. Unique purchasing customers per day
plt.figure(figsize=(10, 6))
plt.plot(daily["day"], daily["customers"], color="#4c72b0")
plt.ylabel("Number of customers")
plt.xticks(
    pd.to_datetime(["2022-10-01", "2022-11-01", "2022-12-01", "2023-01-01"]),
    ["Oct", "Nov", "Dec", "Jan"],
)
plt.tight_layout()
plt.savefig("chart_customers.png")
plt.show()

# 2. Total sales by month, in millions of Altairian Dollars
monthly = daily.groupby("month", sort=True)["sales"].sum() / 1_000_000
plt.figure(figsize=(8, 5))
plt.bar(
    ["Oct", "Nov", "Dec", "Jan"],
    monthly.values,
    color="#a2b9e0",
    width=0.9,
)
plt.xlabel("month")
plt.ylabel("total sales in million of \u20b3")
plt.tight_layout()
plt.savefig("chart_sales.png")
plt.show()

# 3. Average spend per customer each day
plt.figure(figsize=(10, 5))
average = daily["sales"] / daily["customers"]
plt.fill_between(daily["day"], average, color="#a2b9e0")
plt.plot(daily["day"], average, color="#4c72b0", linewidth=1)
plt.ylabel("average spend/customers in \u20b3")
plt.ylim(bottom=0)
plt.xticks(
    pd.to_datetime(["2022-10-01", "2022-11-01", "2022-12-01", "2023-01-01"]),
    ["Oct", "Nov", "Dec", "Jan"],
)
plt.tight_layout()
plt.savefig("chart_average.png")
plt.show()

print("Charts saved successfully")