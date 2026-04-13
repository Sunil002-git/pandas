import pandas as pd
df = pd.read_csv("data.csv", index_col = "Name")

# Selection By Column

# print(df['Name'].to_string())
# print(df['Name'].to_string())
# print(df[['Name','Height','Weight']].to_string())

# SELECTION BY ROWS
# print(df.loc["Pikachu", ["Height", "Weight"]])
# print(df.loc["Charizard":"Blastoise", ["Height", "Weight"]])
# print(df.iloc[0:11:2, 0:3])

pokemon = input("Enter a Pokemon: ")

try:
    print(df.loc[pokemon])
except KeyError:
    print(f"{pokemon} Not Found")