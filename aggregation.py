import pandas as pd
# Aggregate funcitions = Reduces a set of values into a single sunmmary value
#                        Used to summarize and analyze data
#                        Often used with the groupby() function
df = pd.read_csv("data.csv")

# print(df.mean(numeric_only=True))
# print(df.sum(numeric_only=True))
# print(df.min(numeric_only=True))
# print(df.max(numeric_only=True))
# print(df.count())

# Single Column
# print(df["Height"].mean(numeric_only=True))
# print(df["Height"].sum(numeric_only=True))
# print(df["Weight"].min(numeric_only=True))
# print(df["Height"].max(numeric_only=True))
# print(df["Height"].count())

# groupby is a function
group = df.groupby("Type1")

# print(group["Height"].mean())
# print(group["Height"].max())
# print(group["Height"].min())
print(group["Height"].count())