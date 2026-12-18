import pandas as pd
import sqlite3

data = pd.read_csv("employees.csv")

connection = sqlite3.connect("company.db")

data.to_sql("employees", connection,
            if_exists="replace", index=False)

print("Data imported successfully!")

print("Total Employees:", len(data))

connection.close()
