import sqlite3
connection = sqlite3.connect("company.db")
print("Database connected sucessfully!")
connection.close()
