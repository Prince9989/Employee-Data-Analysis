import sqlite3
connection = sqlite3.connect("company.db")
cursor = connection.cursor()
cursor.execute("select * from employees")
records = cursor.fetchall()
for row in records:
    print(row)
print("total records:", len(records))
connection.close()
