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
SELECT event_time, price, user_id
FROM customers
WHERE event_type = 'purchase'
"""
df = pd.read_sql_query(query, conn)
conn.close()

df["event_time"] = pd.to_datetime(df["event_time"])
pd.set_option("display.float_format", lambda value: f"{value:.6f}")
print(df["price"].describe())

plt.style.use("seaborn-v0_8-whitegrid")


def show_boxplot(values, color, showfliers):
    """Draw one horizontal box plot labeled like the subject."""
    plt.figure(figsize=(8, 5))
    plt.boxplot(
        values,
        vert=False,
        patch_artist=True,
        showfliers=showfliers,
        boxprops={"facecolor": color, "edgecolor": "black"},
        medianprops={"color": "black"},
        whiskerprops={"color": "black"},
        capprops={"color": "black"},
        flierprops={"marker": "d", "markerfacecolor": "#555555", "markersize": 5},
    )
    plt.xlabel("price")
    plt.yticks([])
    plt.tight_layout()
    plt.show()


show_boxplot(df["price"], "#8c8c8c", True)
show_boxplot(df["price"], "#8fbc8f", False)

daily = df.groupby(df["event_time"].dt.floor("D"))
average_basket = daily["price"].sum() / daily["user_id"].nunique()
show_boxplot(average_basket, "#4c72b0", True)