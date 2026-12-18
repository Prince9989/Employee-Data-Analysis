import pandas as pd

data = pd.read_csv("employees.csv")

print(data.to_string(index=False))

print("Total Employees:", len(data))

print("Total Columns:", len(data.columns))
