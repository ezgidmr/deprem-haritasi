import pandas as pd

df = pd.read_csv("depremler_temizle.csv", parse_dates=["time"])

df["ulke"] = df["place"].str.split(",").str[-1].str.strip()
print(df["ulke"].value_counts().head(15))

tr = df[df["ulke"] == "Turkey"].copy()
print(tr.shape)

tr.to_csv("depremler_turkiye.csv", index=False)