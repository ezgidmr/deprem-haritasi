import pandas as pd

df= pd.read_csv("depremler.csv")

df= df[["time", "latitude", "longitude", "depth", "mag", "place"]].copy()


df["time"] = pd.to_datetime(df["time"])
df["yil"] = df["time"].dt.year


print(df.isna().sum())
print(df["place"].head(15))


df.to_csv("depremler_temizle.csv", index=False)
print(df.shape)