import pandas as pd
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kutty1703",  # replace with your actual password
    database="tracker_analysis"   # replace with your actual database name
)

# SQL Query for analysis
query = """
    SELECT Country, COUNT(*) AS disaster_count
    FROM disasters
    GROUP BY Country
    ORDER BY disaster_count DESC;
"""

# Read query result into pandas DataFrame
df = pd.read_sql(query, conn)

# Export to CSV
df.to_csv("disaster_count_by_country.csv", index=False)

print("✅ CSV exported successfully.")
conn.close()
