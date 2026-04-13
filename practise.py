# 1. Read CSV and Display
import pandas as pd

df = pd.read_csv("employees.csv")

# print(df[df["dept"] == "IT"])
# print(df["salary"].mean())
# df["bonus"] = df["salary"] * 0.10
# Increase salary for HR by 2000
# df.loc[df["dept"] == "HR", "salary"] += 2000
# Highest Salary Employee
# print(df[df["salary"] == df["salary"].max()])
# print(df.groupby("dept")["salary"].sum())
# Sort by Salary descending
# print(df.sort_values("salary", ascending=False))
# Save Only sales employees into new CSV
# df[df["dept"]== "Sales"].to_csv("sales_team.csv", index=False)
# print(df)

df.to_json("employees.json", indent = 4)