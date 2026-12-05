import pandas as pd

url = (
    "https://earthquake.usgs.gov/fdsnws/event/1/query"
    "?format=csv&starttime=2000-01-01&endtime=2026-12-01"
    "&minlatitude=35.5&maxlatitude=42.5"
    "&minlongitude=25.5&maxlongitude=45"
    "&minmagnitude=3"
)

df = pd.read_csv(url)
print(df.shape)
print(df.head())
df.to_csv("depremler.csv", index=False)