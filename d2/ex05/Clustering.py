import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


# 1. Get customer data from PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="piscineds",
    user="zserobia",
    password="mysecretpassword"
)

customers = pd.read_sql_query("""
    SELECT
        COUNT(*) AS frequency,
        SUM(price) AS monetary,
        EXTRACT(EPOCH FROM (
            MAX(MAX(event_time)) OVER () - MAX(event_time)
        )) / 86400.0 / 30.0 AS recency
    FROM customers
    WHERE event_type = 'purchase'
    GROUP BY user_id
""", conn)

conn.close()


# 2. Prepare data
scaled = StandardScaler().fit_transform(
    customers[["recency", "frequency", "monetary"]]
)


# 3. Divide customers into 3 groups
model = KMeans(n_clusters=3, random_state=42, n_init=10)
customers["group"] = model.fit_predict(scaled)

summary = customers.groupby("group")[["recency", "frequency"]].mean()

loyal = summary["frequency"].idxmax()
inactive = summary["recency"].idxmax()

if loyal == inactive:
    inactive = summary.drop(index=loyal)["recency"].idxmax()

remaining = [g for g in summary.index if g not in (loyal, inactive)]
new = remaining[0] if remaining else loyal

names = {
    loyal: "Loyal customers",
    new: "New customers",
    inactive: "inactive",
}

customers["group_name"] = customers["group"].map(names)


# 4. Number of customers. Loyal is on top, as in the subject.
order = ["Loyal customers", "New customers", "inactive"]
bar_colors = ["#f3d2a4", "#a9b7d0", "#7dcaa5"]
counts = customers["group_name"].value_counts().reindex(order)

plt.figure(figsize=(8, 4))
positions = [2, 1, 0]
plt.barh(positions, [counts[name] for name in order], color=bar_colors)
plt.yticks(positions, order)
for position, name in zip(positions, order):
    plt.text(counts[name], position, f"  {int(counts[name])}", va="center")
plt.xlabel("number of customers")
plt.xlim(0, counts.max() * 1.15)
plt.tight_layout()
plt.show()


# 5. One circle per group. Size is the average amount spent.
plt.figure(figsize=(8, 5))
medians = customers.groupby("group_name")[["recency", "frequency"]].median()
averages = customers.groupby("group_name")["monetary"].mean()

for name, color in zip(order, bar_colors):
    plt.scatter(
        medians.loc[name, "recency"],
        medians.loc[name, "frequency"],
        s=max(averages[name] * 8, 80),
        color=color,
    )
    plt.text(
        medians.loc[name, "recency"] + 0.12,
        medians.loc[name, "frequency"],
        f'Average "{name}": {averages[name]:.0f}\u20b3',
        va="center",
    )

plt.xlabel("Median Recency (month)")
plt.ylabel("Median Frequency")
plt.tight_layout()
plt.show()


# 6. Divide customers into 5 loyalty groups
loyalty = KMeans(n_clusters=5, random_state=42, n_init=10)
customers["cluster"] = loyalty.fit_predict(scaled)

# Sample customers for visualization
sample = customers.sample(n=min(800, len(customers)), random_state=42)

centers = customers.groupby("cluster")[["frequency", "monetary"]].mean()
cluster_colors = ["#d62728", "#ff7f0e", "#9467bd", "#2ca02c", "#1f77b4"]

plt.figure(figsize=(8, 6))
for i, color in enumerate(cluster_colors):
    part = sample[sample["cluster"] == i]
    plt.scatter(part["frequency"], part["monetary"], s=18, color=color)
plt.scatter(
    centers["frequency"],
    centers["monetary"],
    s=220,
    color="yellow",
    edgecolor="black",
    zorder=3,
)
plt.title("Clusters")
plt.tight_layout()
plt.show()


# 7. Plot clusters with centroids
plt.style.use("seaborn-v0_8-whitegrid")
plt.figure(figsize=(8, 6))
points = scaled[:, [0, 1]]
centers = loyalty.cluster_centers_[:, [0, 1]]
region_colors = ["#e74c3c", "#1f4eb8", "#0b3d2e", "#00e5ff", "#ff2bd6"]

for i, color in enumerate(region_colors):
    cluster = points[(customers["cluster"] == i).to_numpy()]
    plt.scatter(cluster[:, 0], cluster[:, 1], s=8, color=color, label=f"Cluster {i + 1}")

plt.scatter(
    centers[:, 0],
    centers[:, 1],
    s=160,
    color="yellow",
    edgecolor="black",
    label="Centroids",
    zorder=3,
)
plt.title("Clusters of customers")
plt.legend()
plt.tight_layout()
plt.show()


# 8. Name the 5 groups by average spending
ranking = customers.groupby("cluster")["monetary"].mean().sort_values(ascending=False)

names = ["platinum", "gold", "silver", "new customer", "inactive customer"]

print("Customer loyalty groups:")

for cluster, name in zip(ranking.index, names):
    size = (customers["cluster"] == cluster).sum()
    print(f"{name}: cluster {cluster + 1}, {size} customers")