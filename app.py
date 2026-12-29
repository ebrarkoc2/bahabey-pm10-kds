import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Çorum Bahabey PM10 KDS", layout="wide")
st.title("Çorum Bahabey PM10 Hava Kalitesi Karar Destek Sistemi")
with st.expander("Metodoloji, Eşik Değerleri ve Sınırlılıklar"):
    st.markdown(
        """
        - **Kapsam:** Yalnızca **Çorum Bahabey** hava kalitesi ölçüm istasyonu verileri kullanılmıştır.
        - **Alarm Eşikleri:** **45 µg/m³** (WHO 24 saatlik referansına dayalı erken uyarı) ve **50 µg/m³** (operasyonel sınır senaryosu).
        - **Girdiler:** Sıcaklık, rüzgâr hızı, bağıl nem ve gecikmeli ölçüm (`Dünkü PM10`) değerleriyle *What-If* simülasyonu yapılır.
        - **Sınırlılıklar:** Kestirimler geçmiş ölçüm/meteoroloji girdilerine bağlıdır; karar destek çıktıları uzman değerlendirmesiyle birlikte yorumlanmalıdır.
        """
    )

model = joblib.load("pm10_mlp_model.joblib")
df = pd.read_csv("bahabey_pm10_ready.csv")

date_col = df.columns[0]
target_col = df.columns[1]
feature_cols = [c for c in df.columns if c not in [date_col, target_col]]

# Tarih seçimi
tarihler = df[date_col].astype(str).tolist()
secili_tarih = st.selectbox("Tarih Seçin", options=tarihler, index=len(tarihler) - 10)
idx = tarihler.index(secili_tarih)

row = df.loc[idx, feature_cols].copy()
gercek = float(df.loc[idx, target_col])

sol, sag = st.columns([1, 1.3])

with sol:
    st.subheader("What-If Simülasyonu")
    thr = st.radio("Alarm Eşiği (µg/m³)", [45.0, 50.0], index=0, horizontal=True)

    # Kullanıcıya anlamlı birkaç değişkeni kaydırıcıyla aç
    ETIKETLER = {
        "avg_temperature_c": "Ortalama Sıcaklık (°C)",
        "avg_wind_speed_ms": "Ortalama Rüzgâr Hızı (m/s)",
        "avg_relative_humidity_pct": "Ortalama Bağıl Nem (%)",
        "pm10_lag_1": "Dünkü PM10 (µg/m³)",
    }
    ayarlanabilir = [c for c in ["avg_temperature_c", "avg_wind_speed_ms", "avg_relative_humidity_pct", "pm10_lag_1"] if c in feature_cols]
    if not ayarlanabilir:
        ayarlanabilir = feature_cols[:4]

    for col in ayarlanabilir:
        val = float(row[col])
        alt = min(val * 0.5, val * 1.5)
        ust = max(val * 0.5, val * 1.5) + 1e-6
        row[col] = st.slider(ETIKETLER.get(col, col), min_value=alt, max_value=ust, value=val)

    X_input = pd.DataFrame([row])[feature_cols]
    tahmin = float(model.predict(X_input)[0])

    st.metric("Tahmin Edilen PM10", f"{tahmin:.1f} µg/m³", delta=f"Gerçek: {gercek:.1f} µg/m³")
    if tahmin >= thr:
        st.error(f"ALARM ({thr:.0f} µg/m³ aşıldı): Hassas gruplara erken uyarı ve denetim önerilir.")
    else:
        st.success("Normal seviye: Rutin izleme.")

with sag:
    st.subheader("Son 30 Gün PM10 Seyri")
    pencere = df.iloc[max(0, idx - 29): idx + 1][[date_col, target_col]].set_index(date_col)
    st.line_chart(pencere)
