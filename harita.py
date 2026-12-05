import pandas as pd
import folium

df = pd.read_csv("depremler_turkiye.csv")

buyuk = df[df["mag"] >= 5].copy()
print(buyuk.shape)

harita = folium.Map(location=[39, 35], zoom_start=6, tiles="CartoDB positron")

for _, satir in buyuk.iterrows():
    folium.CircleMarker(
        location=[satir["latitude"], satir["longitude"]],
        radius=satir["mag"] * 1.5,
        popup=f"{satir['place']}<br>Büyüklük: {satir['mag']}<br>Tarih: {str(satir['time'])[:10]}",
        color="red",
        fill=True,
        fill_opacity=0.5,
    ).add_to(harita)

harita.save("harita.html")