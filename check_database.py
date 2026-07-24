import sqlite3

# Connect to database
conn = sqlite3.connect("expense.db")

cursor = conn.cursor()

# Check tables in database
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("Tables:", tables)

# Show data from expenses table
cursor.execute("SELECT * FROM expenses")

rows = cursor.fetchall()

print("Expenses:")

for row in rows:
    print(row)

conn.close()