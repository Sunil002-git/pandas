# Filtering : Keeping the rows that match a condition

import pandas as pd

df = pd.read_csv("data.csv")

# tall_pokemon = df[df["Height"] >= 2]

# print(tall_pokemon)

# heavy_pokemon = df[df["Weight"] >= 100]

# print(heavy_pokemon)

# legendary_pokemon = df[df["Legendary"] == True]
water_pokemon = df[(df["Type1"] == "Water") |
                   (df["Type2"] == "Water")]
fire_pokemon = df[(df["Type1"] == 'Fire') &
                  (df['Type2'] == 'Flying') ]
print(fire_pokemon)