import numpy as np
import pandas as pd
import streamlit as st

from ui_shared import hero_card, section_heading, footer_box, load_artifacts


def _render_hero():
    # Menampilkan header utama halaman prediksi
    hero_card(
        badge="GARAGE ML PREDICTOR • EKONOMI & BISNIS",
        title="Prediksi Harga Mobil Bekas",
        subtitle_html=(
            "Estimasi valuasi mobil bekas secara instan menggunakan model "
            "<b>Gradient Boosting Regressor</b> dengan transformasi target "
            "<code>log1p</code>. Atur spesifikasi kendaraan di bawah untuk melihat "
            "estimasi harga."
        ),
        icon="directions_car",
    )


def _render_form(model, opsi):
    # Form input untuk menerima spesifikasi kendaraan dari pengguna
    with st.form("form_prediksi_mobil"):
        section_heading("Spesifikasi Kendaraan", icon="tune")
        col1, col2 = st.columns(2)

        with col1:
            default_brand = opsi["brands"].index("Toyota") if "Toyota" in opsi["brands"] else 0
            brand = st.selectbox("🏁 Merek Mobil (Brand)", opsi["brands"], index=default_brand)

            model_year = st.number_input(
                "📅 Tahun Produksi (Model Year)",
                min_value=1990, max_value=2026, value=2019, step=1,
            )
            milage = st.number_input(
                "🛣️ Jarak Tempuh (Miles)",
                min_value=0, max_value=500000, value=35000, step=1000,
            )
            horsepower = st.number_input(
                "🔥 Tenaga Mesin (HP)",
                min_value=50.0, max_value=1200.0, value=220.0, step=5.0,
            )

        with col2:
            default_fuel = opsi["fuel_types"].index("Gasoline") if "Gasoline" in opsi["fuel_types"] else 0
            fuel_type = st.selectbox("⛽ Jenis Bahan Bakar", opsi["fuel_types"], index=default_fuel)

            default_trans = opsi["transmissions"].index("Automatic") if "Automatic" in opsi["transmissions"] else 0
            transmission = st.selectbox("⚙️ Tipe Transmisi", opsi["transmissions"], index=default_trans)

            default_acc = opsi["accidents"].index("None reported") if "None reported" in opsi["accidents"] else 0
            accident = st.selectbox("🛡️ Riwayat Kecelakaan", opsi["accidents"], index=default_acc)

        st.markdown("")
        submit = st.form_submit_button("Hitung Estimasi Harga Sekarang")

    # Mengembalikan status tombol dan data input dalam bentuk dictionary
    return submit, dict(
        brand=brand,
        model_year=int(model_year),
        milage=float(milage),
        horsepower=float(horsepower),
        fuel_type=fuel_type,
        transmission=transmission,
        accident=accident,
    )


def _render_hasil(model, opsi, data):
    # Menghitung umur mobil berdasarkan tahun acuan (default 2026)
    tahun_acuan = opsi.get("tahun_acuan", 2026)
    car_age = max(0, tahun_acuan - data["model_year"])

    # Membentuk DataFrame 1 baris sesuai format fitur yang diharapkan model saat training
    input_df = pd.DataFrame([{
        "brand": data["brand"],
        "model_year": data["model_year"],
        "car_age": car_age,
        "milage": data["milage"],
        "horsepower": data["horsepower"],
        "fuel_type": data["fuel_type"],
        "transmission_clean": data["transmission"],
        "accident": data["accident"],
    }])

    # PROSES PREDIKSI MODEL:
    # 1. Model dilatih dengan target log1p(price), sehingga output berupa log-harga.
    # 2. np.expm1() mengembalikan nilai log ke skala harga asli (USD).
    # 3. Nilai maksimal dibatasi 0 agar tidak ada harga negatif.
    pred_log = model.predict(input_df)[0]
    pred_usd = max(0.0, float(np.expm1(pred_log)))
    
    # Konversi USD ke IDR menggunakan kurs asumsi Rp16.000/$
    pred_idr = pred_usd * 16000

    section_heading("Hasil Estimasi Prediksi", icon="monitoring", margin_top=24)
    r1, r2 = st.columns(2)
    with r1:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-icon-box">
                    <span class="msi">payments</span>
                </div>
                <div class="result-label">Estimasi Harga Pasar (USD)</div>
                <div class="result-value-usd">${pred_usd:,.2f}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with r2:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-icon-box idr">
                    <span class="msi">account_balance</span>
                </div>
                <div class="result-label">Perkiraan Nilai (~Rp16.000/$)</div>
                <div class="result-value-idr">Rp {pred_idr:,.0f}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("")
    # Menampilkan detail input data yang diproses oleh model
    with st.expander("Lihat Detail Fitur yang Diproses Model"):
        st.dataframe(input_df, use_container_width=True)


def render():
    _render_hero()

    # Memuat model ML dan opsi form dari file .joblib
    try:
        model, opsi = load_artifacts()
    except Exception as e:
        st.error(
            f"Gagal memuat artefak model: {e}\n\n"
            "Pastikan 'model_harga_mobil.joblib' dan 'opsi_form_web.joblib' "
            "berada di folder yang sama dengan app.py."
        )
        st.stop()

    # Menampilkan form dan menunggu tombol submit ditekan
    submit, data = _render_form(model, opsi)
    if submit:
        _render_hasil(model, opsi, data)

    footer_box(
        "<b>Sumber Dataset Publik:</b> Kaggle — <i>Used Car Price Prediction Dataset</i> "
        "(<code>taeefnajib/used-car-price-prediction-dataset</code>). "
        "Hasil prediksi merupakan estimasi berbasis data historis dan bukan patokan "
        "harga jual/beli resmi."
    )