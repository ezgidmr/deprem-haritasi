# Türkiye Deprem Haritası

https://turkiye-deprem-haritasi.streamlit.app/

2000'den bugüne Türkiye'de meydana gelen, büyüklüğü 3 ve üzeri depremleri gösteren interaktif bir web uygulaması.

## Özellikler
- Yıl aralığı ve büyüklük filtresi
- Harita üzerinde büyüklüğe göre boyutlanan daireler
- Seçime göre değişen özet göstergeler (deprem sayısı, en büyük deprem, ortalama büyüklük)
- Yıllara göre deprem sayısı grafiği

## Kullanılan Araçlar
Python, Pandas, Folium, Plotly, Streamlit

## Veri
USGS deprem kataloğu. Yer adında "Turkey" geçen kayıtlar alınmıştır, bu yüzden bazı açık deniz depremleri dışarıda kalmış olabilir.

## Bulgular
- Yıllık deprem sayısındaki en büyük tepe 2023'te görülüyor (Şubat 2023 Kahramanmaraş depremleri ve artçıları).
- Düşük büyüklüklerde eski yılların kayıtları daha eksik olabilir, bu yüzden karşılaştırma için büyüklüğü 5 ve üzeri depremler daha güvenilirdir.

## Proje Dosyaları
- veri_indir.py: Veriyi indirir
- temizle.py: Veriyi temizler
- filtre.py: Türkiye depremlerini ayıklar
- app.py: Streamlit uygulaması
