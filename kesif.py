import pandas as pd

df = pd.read_csv("depremler.csv")

print(df.columns.tolist())
print(df.info())
print(df["mag"].describe())
print(df["type"].value_counts())
