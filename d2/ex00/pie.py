import psycopg2
import matplotlib.pyplot as plt

conn = psycopg2.connect(
    host="localhost",
    database="piscineds",
    user="zserobia",
    password="mysecretpassword"
)
cur = conn.cursor()

# Get event type distribution
cur.execute("""
    SELECT event_type, COUNT(*) as count 
    FROM customers 
    GROUP BY event_type 
    ORDER BY count DESC
""")
data = cur.fetchall()

labels = [row[0] for row in data]
sizes = [row[1] for row in data]

# Create pie chart
plt.figure(figsize=(10, 8))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
plt.title('Distribution of Event Types on the Site')
plt.axis('equal')
plt.savefig('pie_chart.png')
plt.show()

print("Pie chart saved as pie_chart.png")
for label, size in zip(labels, sizes):
    print(f"{label}: {size}")

cur.close()
conn.close()