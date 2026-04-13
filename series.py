# # Series
import pandas as pd

data = [100, 200, 300]

series = pd.Series(data)

print(series.loc[0])
print(series[series >= 200])

calories = {"Day 1" : 1750, "Day 2" : 2100, "Day 3": 1700}

series = pd.Series(calories)

series.loc["Day 3"] += 500

print(series.loc["Day 3"])

# # filter by values
print(series[series >= 2000])

# # practise
names = ["Bulbasaur", "Ivysaur", "Venusaur", "Charmander", "Charmeleon", "Charizard"]

name_series = pd.Series(names, index=(1,2,3,4,5,6))
print(name_series)

