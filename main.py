import psycopg2
import os
from dotenv import load_dotenv

# 🔹 Load .env file
load_dotenv()

# 🔹 Get connection string
database_url = os.getenv("DATABASE_URL")

# 🔹 Connect
conn = psycopg2.connect(database_url)
cur = conn.cursor()

# ✅ Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INT
)
""")

# ✅ Insert data
cur.execute("""
INSERT INTO students (name, age)
VALUES (%s, %s)
""", ("Sibi", 20))

conn.commit()

# ✅ Fetch data
cur.execute("SELECT * FROM students")
rows = cur.fetchall()

print("Data:")
for row in rows:
    print(row)

cur.close()
conn.close()