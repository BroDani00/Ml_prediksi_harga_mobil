import base64
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Prediksi Harga Mobil Bekas",
    page_icon="🏎️",
    layout="wide"
)


def get_base64_image(image_path: str) -> str | None:
    p = Path(image_path)
    if p.exists() and p.is_file():
        return base64.b64encode(p.read_bytes()).decode("utf-8")
    return None


@st.cache_resource
def load_artifacts():
    model = joblib.load("model_harga_mobil.joblib")
    opsi = joblib.load("opsi_form_web.joblib")
    return model, opsi


try:
    model, opsi = load_artifacts()
except Exception as e:
    st.error(
        f"Gagal memuat artefak model: {e}\n\n"
        "Pastikan 'model_harga_mobil.joblib' dan 'opsi_form_web.joblib' "
        "berada di folder yang sama dengan app.py."
    )
    st.stop()

# Cari gambar latar mobil modifikasi (mendukung bg_mobil.jpg / png / webp)
bg_b64 = None
bg_mime = "image/jpeg"
for candidate, mime in [
    ("bg_mobil.jpg", "image/jpeg"),
    ("bg_mobil.jpeg", "image/jpeg"),
    ("bg_mobil.png", "image/png"),
    ("bg_mobil.webp", "image/webp"),
]:
    encoded = get_base64_image(candidate)
    if encoded:
        bg_b64 = encoded
        bg_mime = mime
        break

if bg_b64:
    bg_layer_css = f"""
    .stApp {{
        background-image:
            linear-gradient(135deg, rgba(9, 13, 22, 0.88) 0%, rgba(15, 23, 42, 0.78) 55%, rgba(9, 13, 22, 0.90) 100%),
            url("data:{bg_mime};base64,{bg_b64}");
        background-size: cover;
        background-position: center center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }}
    """
else:
    bg_layer_css = """
    .stApp {
        background:
            radial-gradient(circle at 15% 20%, rgba(239, 68, 68, 0.16), transparent 40%),
            radial-gradient(circle at 85% 75%, rgba(56, 189, 248, 0.14), transparent 45%),
            linear-gradient(135deg, #090d16 0%, #0f172a 55%, #090d16 100%);
    }
    """

# Custom CSS: Glassmorphism Card + Animasi Tombol, Icon & Card
st.markdown(
    f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Plus Jakarta Sans', sans-serif;
        }}

        {bg_layer_css}

        /* Haluskan padding atas bawaan Streamlit */
       /* Tambah padding-top agar tidak tertutup header bawaan Streamlit */
        .block-container {{
            padding-top: 4rem;
            padding-bottom: 3rem;
            max-width: 1120px;
        }}

        /* Animasi melayang halus untuk icon (jarak kecil agar tidak terpotong) */
        @keyframes floatIcon {{
            0%, 100% {{ transform: translateY(0px) rotate(0deg); }}
            50% {{ transform: translateY(-3px) rotate(2deg); }}
        }}
        /* Animasi muncul halus untuk card */
        @keyframes fadeSlideUp {{
            from {{
                opacity: 0;
                transform: translateY(14px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}

        /* Animasi kilau halus pada garis aksen */
        @keyframes pulseGlow {{
            0%, 100% {{ box-shadow: 0 0 18px rgba(239, 68, 68, 0.25); }}
            50% {{ box-shadow: 0 0 28px rgba(56, 189, 248, 0.35); }}
        }}

        /* Hero Banner Card */
        .hero-card {{
            background: rgba(15, 23, 42, 0.72);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 20px;
            padding: 24px 28px;
            margin-bottom: 22px;
            animation: fadeSlideUp 0.55s ease-out, pulseGlow 4s infinite ease-in-out;
            transition: transform 0.3s ease, border-color 0.3s ease;
        }}

        .hero-card:hover {{
            transform: translateY(-3px);
            border-color: rgba(248, 113, 113, 0.5);
        }}

        .hero-badge {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(239, 68, 68, 0.16);
            border: 1px solid rgba(248, 113, 113, 0.4);
            color: #fca5a5;
            padding: 5px 12px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.4px;
            margin-bottom: 10px;
        }}

        .hero-icon {{
            display: inline-block;
            padding-top: 6px;
            font-size: 2.1rem;
            line-height: 1.1;
            animation: floatIcon 2.8s ease-in-out infinite;
            margin-right: 10px;
            vertical-align: middle;
        }}

        header[data-testid="stHeader"] {{
            background: transparent !important;
        }}

        .hero-title {{
            display: inline;
            font-size: 2rem;
            font-weight: 800;
            background: linear-gradient(90deg, #ffffff 0%, #bae6fd 55%, #fca5a5 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            vertical-align: middle;
        }}

        .hero-sub {{
            color: #cbd5e1;
            font-size: 0.98rem;
            margin-top: 8px;
            margin-bottom: 0;
            line-height: 1.55;
        }}

        /* Container Form & Hasil agar terasa seperti Glass Panel */
        div[data-testid="stForm"] {{
            background: rgba(15, 23, 42, 0.75);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 20px;
            padding: 22px 24px;
            animation: fadeSlideUp 0.65s ease-out;
            transition: border-color 0.3s ease, box-shadow 0.3s ease;
        }}

        div[data-testid="stForm"]:hover {{
            border-color: rgba(56, 189, 248, 0.45);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
        }}

        /* Tombol Prediksi Dinamis */
        div[data-testid="stFormSubmitButton"] > button {{
            width: 100%;
            border: none !important;
            border-radius: 14px !important;
            padding: 0.75rem 1.4rem !important;
            font-weight: 700 !important;
            font-size: 1rem !important;
            letter-spacing: 0.3px;
            color: #ffffff !important;
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 45%, #0284c7 100%) !important;
            background-size: 200% 200% !important;
            transition: all 0.3s cubic-bezier(0.22, 1, 0.36, 1) !important;
            box-shadow: 0 8px 20px rgba(239, 68, 68, 0.28) !important;
        }}

        div[data-testid="stFormSubmitButton"] > button:hover {{
            transform: translateY(-3px) scale(1.01) !important;
            background-position: right center !important;
            box-shadow: 0 14px 28px rgba(56, 189, 248, 0.38) !important;
        }}

        div[data-testid="stFormSubmitButton"] > button:active {{
            transform: translateY(0px) scale(0.99) !important;
        }}

        /* Card Hasil Prediksi Dinamis */
        .result-card {{
            background: rgba(15, 23, 42, 0.80);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(56, 189, 248, 0.35);
            border-radius: 18px;
            padding: 20px 22px;
            animation: fadeSlideUp 0.45s ease-out;
            transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
        }}

        .result-card:hover {{
            transform: translateY(-5px);
            border-color: rgba(248, 113, 113, 0.65);
            box-shadow: 0 14px 30px rgba(0, 0, 0, 0.4);
        }}

        .result-icon {{
            font-size: 1.5rem;
            display: inline-block;
            animation: floatIcon 3s ease-in-out infinite;
        }}

        .result-label {{
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.7px;
            color: #94a3b8;
            font-weight: 600;
            margin-top: 6px;
        }}

        .result-value-usd {{
            font-size: 1.9rem;
            font-weight: 800;
            color: #38bdf8;
            margin-top: 4px;
        }}

        .result-value-idr {{
            font-size: 1.7rem;
            font-weight: 800;
            color: #4ade80;
            margin-top: 4px;
        }}

        .footer-box {{
            background: rgba(15, 23, 42, 0.65);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 14px;
            padding: 14px 18px;
            margin-top: 24px;
            color: #94a3b8;
            font-size: 0.85rem;
        }}
    </style>
    """,
    unsafe_allow_html=True
)

# Hero Header
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-badge">⚡ GARAGE ML PREDICTOR • EKONOMI & BISNIS</div>
        <div>
            <span class="hero-icon">🏎️</span>
            <h1 class="hero-title">Prediksi Harga Mobil Bekas</h1>
        </div>
        <p class="hero-sub">
            Estimasi valuasi mobil bekas secara instan menggunakan model <b>Gradient Boosting Regressor</b>
            dengan transformasi target <code>log1p</code>. Atur spesifikasi kendaraan di bawah untuk melihat estimasi harga.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

if not bg_b64:
    st.info(
        "💡 Tips aksen latar: letakkan gambar mobil modifikasi bernama **`bg_mobil.jpg`** "
        "(atau `.png` / `.webp`) di folder proyek yang sama dengan `app.py` lalu refresh halaman."
    )

# Form Input Fitur Baru
with st.form("form_prediksi_mobil"):
    st.markdown("### 🛠️ Spesifikasi Kendaraan")
    col1, col2 = st.columns(2)

    with col1:
        default_brand_idx = opsi["brands"].index("Toyota") if "Toyota" in opsi["brands"] else 0
        brand = st.selectbox("🏁 Merek Mobil (Brand)", opsi["brands"], index=default_brand_idx)

        model_year = st.number_input(
            "📅 Tahun Produksi (Model Year)",
            min_value=1990,
            max_value=2026,
            value=2019,
            step=1
        )

        milage = st.number_input(
            "🛣️ Jarak Tempuh (Miles)",
            min_value=0,
            max_value=500000,
            value=35000,
            step=1000
        )

        horsepower = st.number_input(
            "🔥 Tenaga Mesin (HP)",
            min_value=50.0,
            max_value=1200.0,
            value=220.0,
            step=5.0
        )

    with col2:
        default_fuel_idx = opsi["fuel_types"].index("Gasoline") if "Gasoline" in opsi["fuel_types"] else 0
        fuel_type = st.selectbox("⛽ Jenis Bahan Bakar", opsi["fuel_types"], index=default_fuel_idx)

        default_trans_idx = opsi["transmissions"].index("Automatic") if "Automatic" in opsi["transmissions"] else 0
        transmission = st.selectbox("⚙️ Tipe Transmisi", opsi["transmissions"], index=default_trans_idx)

        default_acc_idx = opsi["accidents"].index("None reported") if "None reported" in opsi["accidents"] else 0
        accident = st.selectbox("🛡️ Riwayat Kecelakaan", opsi["accidents"], index=default_acc_idx)

    st.markdown("")
    submit = st.form_submit_button("🚀 Hitung Estimasi Harga Sekarang")

# Proses & Tampilan Hasil Prediksi Dinamis
if submit:
    tahun_acuan = opsi.get("tahun_acuan", 2026)
    car_age = max(0, tahun_acuan - int(model_year))

    input_df = pd.DataFrame([{
        "brand": brand,
        "model_year": int(model_year),
        "car_age": int(car_age),
        "milage": float(milage),
        "horsepower": float(horsepower),
        "fuel_type": fuel_type,
        "transmission_clean": transmission,
        "accident": accident
    }])

    pred_log = model.predict(input_df)[0]
    pred_usd = max(0.0, float(np.expm1(pred_log)))
    pred_idr = pred_usd * 16000  # Kurs referensi estimasi

    st.markdown("### 📊 Hasil Estimasi Prediksi")
    r1, r2 = st.columns(2)

    with r1:
        st.markdown(
            f"""
            <div class="result-card">
                <span class="result-icon">💵</span>
                <div class="result-label">Estimasi Harga Pasar (USD)</div>
                <div class="result-value-usd">${pred_usd:,.2f}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with r2:
        st.markdown(
            f"""
            <div class="result-card">
                <span class="result-icon">🇮🇩</span>
                <div class="result-label">Perkiraan Nilai (~Rp16.000/$)</div>
                <div class="result-value-idr">Rp {pred_idr:,.0f}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("")
    with st.expander("🔍 Lihat Detail Fitur yang Diproses Model"):
        st.dataframe(input_df, use_container_width=True)

# Footer Sumber Dataset
st.markdown(
    """
    <div class="footer-box">
        <b>Sumber Dataset Publik:</b> Kaggle — <i>Used Car Price Prediction Dataset</i>
        (<code>taeefnajib/used-car-price-prediction-dataset</code>).
        Hasil prediksi merupakan estimasi berbasis data historis dan bukan patokan harga jual/beli resmi.
    </div>
    """,
    unsafe_allow_html=True
)