# Çorum Bahabey PM10 Hava Kalitesi Karar Destek Sistemi

Bu depo, **Çorum Bahabey** hava kalitesi ölçüm istasyonu için geliştirilen PM10 kestirim modelini ve etkileşimli Karar Destek Sistemi (KDS) arayüzünü içerir. Çalışma yalnızca Bahabey istasyonu kapsamındadır.

## Özellikler
- **Tarih Bazlı İnceleme:** Seçilen tarih için gerçek PM10 değeri, model tahmini ve son 30 günlük PM10 seyri grafiği.
- **What-If Simülasyonu:** Meteorolojik ve gecikmeli değişkenlerle anlık senaryo testi:
  - Ortalama Sıcaklık (°C) (`avg_temperature_c`)
  - Ortalama Rüzgâr Hızı (m/s) (`avg_wind_speed_ms`)
  - Ortalama Bağıl Nem (%) (`avg_relative_humidity_pct`)
  - Dünkü PM10 (µg/m³) (`pm10_lag_1`)
- **İkili Alarm Eşiği:**
  - **45 µg/m³:** Sağlık odaklı erken uyarı referansı (WHO 24 saatlik kılavuz yaklaşımı)
  - **50 µg/m³:** Operasyonel eşik / sınır senaryosu

## Depo İçeriği
- `app.py`: Streamlit KDS uygulaması
- `pm10_mlp_model.joblib`: Eğitilmiş MLP kestirim modeli
- `bahabey_pm10_ready.csv`: Bahabey istasyonu için hazırlanmış veri seti
- `requirements.txt`: Gerekli Python paketleri (`streamlit`, `pandas`, `numpy`, `joblib`, `scikit-learn==1.6.1`)
- `runtime.txt`: Ortam sabitlenmesi için Python sürüm tanımı (`python-3.12`)

## Canlı Yayın
- Streamlit Community Cloud bağlantısı: `[CANLI_STREAMLIT_LINKI]`

## Kapsam ve Sınırlılıklar
- Model girdileri geçmiş ölçüm ve gecikmeli (`pm10_lag_1`) değerlere dayandığından, karar destek çıktıları uzman değerlendirmesiyle birlikte yorumlanmalıdır.
