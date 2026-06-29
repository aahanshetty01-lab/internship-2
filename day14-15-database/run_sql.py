import sqlite3

# Connect to (or create) the database
conn = sqlite3.connect('company.db')
cursor = conn.cursor()

# Read and execute the SQL file
with open('queries.sql', 'r') as f:
    sql_script = f.read()

# Execute all the SQL commands at once
cursor.executescript(sql_script)
conn.commit()

# Print the results so you can see them in your terminal
print("--- DATABASE CREATED AND QUERIES EXECUTED ---")
print("\nEmployees List:")
for row in cursor.execute("SELECT * FROM employees"):
    print(row)

conn.close()