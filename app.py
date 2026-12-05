import pandas as pd
import folium
import streamlit as st
from streamlit_folium import st_folium
import plotly.express as px

st.set_page_config(page_title="Türkiye Deprem Haritası", layout="wide")

st.title("Türkiye Deprem Haritası")
st.write("2000'den bugüne Türkiye'deki depremler (USGS verisi)")


@st.cache_data
def veri_yukle():
    df = pd.read_csv("depremler_turkiye.csv", parse_dates=["time"])
    return df


df = veri_yukle()

st.sidebar.header("Filtreler")

yil_min, yil_max = st.sidebar.slider(
    "Yıl aralığı",
    int(df["yil"].min()),
    int(df["yil"].max()),
    (2015, int(df["yil"].max())),
)

mag_min = st.sidebar.slider("En düşük büyüklük", 3.0, 7.0, 5.0, 0.1)

filtreli = df[
    (df["yil"] >= yil_min) & (df["yil"] <= yil_max) & (df["mag"] >= mag_min)
]

kol1, kol2, kol3 = st.columns(3)
kol1.metric("Deprem sayısı", len(filtreli))
kol2.metric("En büyük deprem", filtreli["mag"].max() if len(filtreli) > 0 else "-")
kol3.metric("Ortalama büyüklük", round(filtreli["mag"].mean(), 2) if len(filtreli) > 0 else "-")

harita = folium.Map(location=[39, 35], zoom_start=6, tiles="OpenStreetMap")

for _, satir in filtreli.iterrows():
    folium.CircleMarker(
        location=[satir["latitude"], satir["longitude"]],
        radius=satir["mag"] * 1.5,
        popup=f"{satir['place']}<br>Büyüklük: {satir['mag']}<br>Tarih: {str(satir['time'])[:10]}",
        color="red",
        fill=True,
        fill_opacity=0.5,
    ).add_to(harita)

st_folium(harita, width=1200, height=600)


st.subheader("Yıllara göre deprem sayısı")

yillik = (
    df[df["mag"] >= mag_min]
    .groupby("yil")
    .size()
    .reset_index(name="deprem_sayisi")
)

fig = px.bar(yillik, x="yil", y="deprem_sayisi")
st.plotly_chart(fig)