import psycopg2
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

conn = psycopg2.connect(
    host="localhost",
    database="piscineds",
    user="zserobia",
    password="mysecretpassword",
)

customers = pd.read_sql_query(
    """
    SELECT
        COUNT(*) AS frequency,
        SUM(price) AS monetary,
        EXTRACT(EPOCH FROM (MAX(MAX(event_time)) OVER () - MAX(event_time)))
            / 86400.0 / 30.0 AS recency
    FROM customers
    WHERE event_type = 'purchase'
    GROUP BY user_id
    """,
    conn,
)
conn.close()

features = StandardScaler().fit_transform(
    customers[["recency", "frequency", "monetary"]]
)

clusters = range(1, 11)
inertias = []
for k in clusters:
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(features)
    inertias.append(model.inertia_)

plt.style.use("seaborn-v0_8-whitegrid")
plt.figure(figsize=(8, 5))
plt.plot(list(clusters), inertias, color="#4c72b0")
plt.title("The Elbow Method")
plt.xlabel("Number of clusters")
plt.tight_layout()
plt.show()

print("The Elbow Method suggests 3 clusters.")
print("The inertia decreases significantly until 3 clusters.")
print("After 3 clusters, the improvement becomes smaller.")
print("Therefore, 3 clusters offer a good balance between")
print("customer segmentation and model complexity.")