
import sqlite3
import pandas as pd

connection = sqlite3.connect("company.db")

connection.execute("PRAGMA query_only = ON")

print("Database connected successfully!")

while True:

    query = input("\nEnter SQL Query: ")

    if query.lower().strip() == "exit":
        break

    try:
        result = pd.read_sql_query(query, connection)

        print(result.to_string(index=False))

    except Exception as e:
        print("Error:", e)

connection.close()

print("Database connection closed!")
