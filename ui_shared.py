import joblib
import streamlit as st


# ──────────────────────────────────────────────────────────
# 1. ARTEFAK MODEL
# ──────────────────────────────────────────────────────────
@st.cache_resource
def load_artifacts():
    """
    Memuat model Machine Learning dan opsi form dari file .joblib.
    Menggunakan @st.cache_resource agar model hanya dimuat sekali (saat aplikasi
    pertama kali dijalankan) dan tidak di-load ulang setiap ada interaksi UI.
    Ini membuat aplikasi jauh lebih ringan dan responsif.
    """
    model = joblib.load("model_harga_mobil.joblib")
    opsi = joblib.load("opsi_form_web.joblib")
    return model, opsi


# ──────────────────────────────────────────────────────────
# 2. LAYER BACKGROUND (CSS GRADIENTS)
# ──────────────────────────────────────────────────────────
def _bg_layer_css() -> str:
    """
    Menghasilkan CSS background menggunakan kombinasi radial-gradient.
    Pendekatan ini lebih ringan dibanding memuat file gambar besar (seperti bg_mobil.jpg),
    memberikan efek pencahayaan futuristik di sudut-sudut layar, dan responsif.
    """
    return """
    .stApp {
        background: 
            radial-gradient(circle at 10% 20%, rgba(239, 68, 68, 0.12), transparent 35%),
            radial-gradient(circle at 90% 80%, rgba(56, 189, 248, 0.12), transparent 35%),
            radial-gradient(circle at 50% 50%, rgba(15, 23, 42, 0.8), transparent 100%),
            linear-gradient(135deg, #090d16 0%, #0f172a 50%, #090d16 100%);
        background-size: cover;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }
    """


# ──────────────────────────────────────────────────────────
# 3. CSS GLOBAL
# ──────────────────────────────────────────────────────────
def inject_css():
    """
    Menyuntikkan semua aturan CSS kustom ke dalam halaman Streamlit.
    Termasuk import font (Plus Jakarta Sans & Material Symbols), animasi,
    styling form, tombol, card, dan sidebar.
    """
    st.markdown(
        f"""
        <style>
            /* Mengimpor Font Google: Plus Jakarta Sans (untuk teks) dan Material Symbols (untuk ikon) */
            @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');

            /* Mengatur font utama aplikasi */
            html, body, [class*="css"] {{
                font-family: 'Plus Jakarta Sans', sans-serif;
            }}

            /* Memanggil fungsi background gradient */
            {_bg_layer_css()}

            /* Kelas helper untuk ikon Material Symbols */
            .msi {{
                font-family: 'Material Symbols Rounded';
                font-weight: normal;
                font-style: normal;
                font-size: 1.25rem;
                line-height: 1;
                letter-spacing: normal;
                text-transform: none;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                white-space: nowrap;
                word-wrap: normal;
                direction: ltr;
                -webkit-font-feature-settings: 'liga';
                -webkit-font-smoothing: antialiased;
                font-variation-settings: 'FILL' 0, 'wght' 500, 'GRAD' 0, 'opsz' 24;
                vertical-align: middle;
            }}
            /* Varian ikon yang terisi penuh (solid) */
            .msi-filled {{
                font-variation-settings: 'FILL' 1, 'wght' 500, 'GRAD' 0, 'opsz' 24;
            }}

            /* Mengatur batas lebar maksimal konten dan padding atas/bawah */
            .block-container {{
                padding-top: 3.2rem;
                padding-bottom: 3rem;
                max-width: 1120px;
            }}

            /* ── ANIMASI ── */
            @keyframes floatIcon {{
                0%, 100% {{ transform: translateY(0px) rotate(0deg); }}
                50%      {{ transform: translateY(-3px) rotate(2deg); }}
            }}
            @keyframes fadeSlideUp {{
                from {{ opacity: 0; transform: translateY(14px); }}
                to   {{ opacity: 1; transform: translateY(0); }}
            }}
            @keyframes pulseGlow {{
                0%, 100% {{ box-shadow: 0 0 18px rgba(239, 68, 68, 0.25); }}
                50%      {{ box-shadow: 0 0 28px rgba(56, 189, 248, 0.35); }}
            }}
            @keyframes shineSweep {{
                0%   {{ background-position: -200% center; }}
                100% {{ background-position: 200% center; }}
            }}

            /* ── HERO CARD (Kartu Header Atas) ── */
            .hero-card {{
                background: rgba(15, 23, 42, 0.72); /* Warna slate gelap transparan */
                backdrop-filter: blur(14px); /* Efek kaca (glassmorphism) */
                -webkit-backdrop-filter: blur(14px);
                border: 1px solid rgba(148, 163, 184, 0.22);
                border-radius: 22px;
                padding: 26px 30px;
                margin-bottom: 24px;
                animation: fadeSlideUp 0.55s ease-out, pulseGlow 4s infinite ease-in-out;
                transition: transform 0.3s ease, border-color 0.3s ease;
                position: relative;
                overflow: hidden;
            }}
            /* Garis gradien animasi di bagian atas hero card */
            .hero-card::before {{
                content: "";
                position: absolute;
                top: 0; left: 0; right: 0;
                height: 2px;
                background: linear-gradient(90deg, transparent, #ef4444, #38bdf8, transparent);
                background-size: 200% auto;
                animation: shineSweep 4s linear infinite;
            }}
            .hero-card:hover {{
                transform: translateY(-3px);
                border-color: rgba(248, 113, 113, 0.5);
            }}

            /* Badge kecil di dalam hero card (contoh: "GARAGE ML PREDICTOR") */
            .hero-badge {{
                display: inline-flex;
                align-items: center;
                gap: 6px;
                background: rgba(239, 68, 68, 0.16);
                border: 1px solid rgba(248, 113, 113, 0.4);
                color: #fca5a5;
                padding: 6px 14px;
                border-radius: 999px;
                font-size: 0.76rem;
                font-weight: 600;
                letter-spacing: 0.5px;
                margin-bottom: 12px;
            }}
            .hero-badge .msi {{ font-size: 1rem; }}

            /* Baris judul hero (ikon + teks) */
            .hero-title-row {{
                display: flex;
                align-items: center;
                gap: 12px;
                margin: 0;
            }}

            /* Kotak ikon di sebelah kiri judul */
            .hero-icon-box {{
                display: inline-flex;
                align-items: center;
                justify-content: center;
                width: 52px;
                height: 52px;
                border-radius: 14px;
                background: linear-gradient(135deg, rgba(239, 68, 68, 0.25), rgba(56, 189, 248, 0.25));
                border: 1px solid rgba(248, 113, 113, 0.45);
                animation: floatIcon 2.8s ease-in-out infinite; /* Efek melayang */
                flex-shrink: 0;
            }}
            .hero-icon-box .msi {{ font-size: 2rem; color: #ffffff; }}

            /* Judul utama dengan efek teks gradien */
            .hero-title {{
                font-size: 2rem;
                font-weight: 800;
                margin: 0;
                background: linear-gradient(90deg, #ffffff 0%, #bae6fd 55%, #fca5a5 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                line-height: 1.2;
            }}

            /* Sub-judul di bawah hero title */
            .hero-sub {{
                color: #cbd5e1;
                font-size: 0.97rem;
                margin-top: 12px;
                margin-bottom: 0;
                line-height: 1.6;
            }}
            /* Styling untuk tag <code> di dalam sub-judul */
            .hero-sub code {{
                background: rgba(56, 189, 248, 0.12);
                color: #7dd3fc;
                padding: 2px 6px;
                border-radius: 6px;
                font-size: 0.86em;
            }}

            /* Menghilangkan background default header Streamlit */
            header[data-testid="stHeader"] {{ background: transparent !important; }}

            /* ── FORM ── */
            div[data-testid="stForm"] {{
                background: rgba(15, 23, 42, 0.75);
                backdrop-filter: blur(14px);
                -webkit-backdrop-filter: blur(14px);
                border: 1px solid rgba(148, 163, 184, 0.22);
                border-radius: 22px;
                padding: 26px 26px;
                animation: fadeSlideUp 0.65s ease-out;
                transition: border-color 0.3s ease, box-shadow 0.3s ease;
            }}
            div[data-testid="stForm"]:hover {{
                border-color: rgba(56, 189, 248, 0.45);
                box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
            }}

            /* ── SUB-BAGIAN HEADING ── */
            .section-heading {{
                display: flex;
                align-items: center;
                gap: 10px;
                font-size: 1.15rem;
                font-weight: 700;
                color: #e2e8f0;
                margin-bottom: 18px;
            }}
            .section-heading .msi {{
                font-size: 1.5rem;
                color: #38bdf8;
                font-variation-settings: 'FILL' 1, 'wght' 500, 'GRAD' 0, 'opsz' 24;
            }}

            /* ── TOMBOL SUBMIT FORM ── */
            div[data-testid="stFormSubmitButton"] > button {{
                width: 100%;
                border: none !important;
                border-radius: 14px !important;
                padding: 0.85rem 1.4rem !important;
                font-weight: 700 !important;
                font-size: 1rem !important;
                letter-spacing: 0.3px;
                color: #ffffff !important;
                background: linear-gradient(135deg, #ef4444 0%, #dc2626 45%, #0284c7 100%) !important;
                background-size: 200% 200% !important;
                transition: all 0.3s cubic-bezier(0.22, 1, 0.36, 1) !important;
                box-shadow: 0 8px 20px rgba(239, 68, 68, 0.28) !important;
                display: flex !important;
                align-items: center;
                justify-content: center;
                gap: 10px;
            }}
            div[data-testid="stFormSubmitButton"] > button:hover {{
                transform: translateY(-3px) scale(1.01) !important;
                background-position: right center !important;
                box-shadow: 0 14px 28px rgba(56, 189, 248, 0.38) !important;
            }}
            div[data-testid="stFormSubmitButton"] > button:active {{
                transform: translateY(0px) scale(0.99) !important;
            }}

            /* ── KARTU HASIL PREDIKSI (RESULT CARD) ── */
            .result-card {{
                background: rgba(15, 23, 42, 0.80);
                backdrop-filter: blur(14px);
                border: 1px solid rgba(56, 189, 248, 0.35);
                border-radius: 18px;
                padding: 22px 24px;
                animation: fadeSlideUp 0.45s ease-out;
                transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
                position: relative;
                overflow: hidden;
            }}
            /* Efek cahaya di pojok kanan atas kartu */
            .result-card::after {{
                content: "";
                position: absolute;
                inset: 0;
                background: radial-gradient(circle at top right, rgba(56, 189, 248, 0.10), transparent 60%);
                pointer-events: none;
            }}
            .result-card:hover {{
                transform: translateY(-5px);
                border-color: rgba(248, 113, 113, 0.65);
                box-shadow: 0 14px 30px rgba(0, 0, 0, 0.4);
            }}
            /* Kotak ikon kecil di dalam result card */
            .result-icon-box {{
                display: inline-flex;
                align-items: center;
                justify-content: center;
                width: 38px;
                height: 38px;
                border-radius: 10px;
                background: rgba(56, 189, 248, 0.15);
                border: 1px solid rgba(56, 189, 248, 0.35);
            }}
            .result-icon-box .msi {{
                font-size: 1.3rem;
                color: #38bdf8;
                font-variation-settings: 'FILL' 1, 'wght' 600, 'GRAD' 0, 'opsz' 24;
            }}
            /* Varian khusus IDR (warna hijau) */
            .result-icon-box.idr {{
                background: rgba(74, 222, 128, 0.15);
                border-color: rgba(74, 222, 128, 0.4);
            }}
            .result-icon-box.idr .msi {{ color: #4ade80; }}
            /* Label teks di dalam result card */
            .result-label {{
                font-size: 0.82rem;
                text-transform: uppercase;
                letter-spacing: 0.7px;
                color: #94a3b8;
                font-weight: 600;
                margin-top: 14px;
            }}
            /* Nilai USD (Biru) */
            .result-value-usd {{
                font-size: 1.9rem;
                font-weight: 800;
                color: #38bdf8;
                margin-top: 4px;
                line-height: 1.15;
            }}
            /* Nilai IDR (Hijau) */
            .result-value-idr {{
                font-size: 1.7rem;
                font-weight: 800;
                color: #4ade80;
                margin-top: 4px;
                line-height: 1.15;
            }}

            /* ── FOOTER BOX (Kotak Catatan Bawah) ── */
            .footer-box {{
                display: flex;
                align-items: flex-start;
                gap: 10px;
                background: rgba(15, 23, 42, 0.65);
                border: 1px solid rgba(148, 163, 184, 0.16);
                border-radius: 14px;
                padding: 14px 18px;
                margin-top: 24px;
                color: #94a3b8;
                font-size: 0.85rem;
                line-height: 1.55;
            }}
            .footer-box .msi {{
                font-size: 1.15rem;
                color: #64748b;
                flex-shrink: 0;
                margin-top: 1px;
            }}
            .footer-box code {{
                background: rgba(148, 163, 184, 0.12);
                padding: 1px 6px;
                border-radius: 5px;
                color: #cbd5e1;
                font-size: 0.9em;
            }}

            /* ── CONTENT CARD (Untuk Halaman Statis seperti Tentang & Model) ── */
            .content-card {{
                background: rgba(15, 23, 42, 0.72);
                backdrop-filter: blur(14px);
                border: 1px solid rgba(148, 163, 184, 0.22);
                border-radius: 18px;
                padding: 22px 26px;
                margin-bottom: 18px;
                animation: fadeSlideUp 0.55s ease-out;
                color: #cbd5e1;
                line-height: 1.7;
            }}
            .content-card h3 {{
                color: #f1f5f9;
                margin-top: 0;
                margin-bottom: 10px;
                font-size: 1.15rem;
                display: flex;
                align-items: center;
                gap: 8px;
            }}
            .content-card h3 .msi {{ color: #38bdf8; }}
            .content-card ul {{ margin-bottom: 0; }}
            .content-card code {{
                background: rgba(56, 189, 248, 0.12);
                color: #7dd3fc;
                padding: 2px 6px;
                border-radius: 6px;
                font-size: 0.9em;
            }}

            /* ── TEAM MEMBER CARD (Untuk Halaman Pembuat - versi kartu) ── */
            .team-card {{
                background: rgba(15, 23, 42, 0.65);
                border: 1px solid rgba(148, 163, 184, 0.2);
                border-radius: 18px;
                padding: 24px 20px;
                text-align: center;
                transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
                height: 100%;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
            }}
            .team-card:hover {{
                transform: translateY(-5px);
                border-color: rgba(56, 189, 248, 0.6);
                box-shadow: 0 12px 24px rgba(0, 0, 0, 0.4);
            }}
            .team-avatar {{
                width: 75px; height: 75px; border-radius: 50%;
                background: linear-gradient(135deg, #ef4444, #0284c7);
                display: flex; align-items: center; justify-content: center;
                font-size: 1.8rem; font-weight: bold; color: white;
                margin-bottom: 15px;
                box-shadow: 0 4px 10px rgba(0,0,0,0.3);
            }}
            .team-name {{
                font-size: 1.1rem; font-weight: 700; color: #f1f5f9; margin: 0 0 4px 0;
            }}
            .team-role {{
                font-size: 0.85rem; color: #38bdf8; font-weight: 600; margin: 0 0 15px 0;
            }}
            .team-social {{
                display: flex; gap: 12px; margin-top: auto;
            }}
            .team-social a {{
                text-decoration: none; background: rgba(148, 163, 184, 0.15);
                padding: 8px 12px; border-radius: 8px; color: #cbd5e1;
                transition: background 0.2s;
            }}
            .team-social a:hover {{
                background: rgba(56, 189, 248, 0.25); color: #fff;
            }}

            /* ── SIDEBAR ── */
            div[data-testid="stSidebar"] {{ background: rgba(9, 13, 22, 0.92); }}
            .nav-link {{
                border-radius: 10px !important;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# ──────────────────────────────────────────────────────────
# 4. KOMPONEN REUSABLE (Dapat Digunakan di Banyak Halaman)
# ──────────────────────────────────────────────────────────
def hero_card(badge: str, title: str, subtitle_html: str, icon: str = "directions_car"):
    """
    Membuat kartu header utama di bagian atas setiap halaman.
    Parameter:
    - badge: Teks label kecil di atas judul (misal "TENTANG WEBSITE").
    - title: Judul besar halaman.
    - subtitle_html: Teks deskripsi (bisa berisi tag HTML seperti <b> atau <code>).
    - icon: Nama ikon Material Symbols (default: directions_car).
    """
    st.markdown(
        f"""
        <div class="hero-card">
            <div class="hero-badge">
                <span class="msi">bolt</span>
                <span>{badge}</span>
            </div>
            <div class="hero-title-row">
                <div class="hero-icon-box">
                    <span class="msi msi-filled">{icon}</span>
                </div>
                <h1 class="hero-title">{title}</h1>
            </div>
            <p class="hero-sub">{subtitle_html}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_heading(text: str, icon: str = "tune", margin_top: int = 0):
    """
    Membuat judul sub-bagian dengan ikon di sebelah kiri.
    Parameter:
    - text: Teks judul.
    - icon: Nama ikon Material Symbols.
    - margin_top: Jarak spasi dari elemen di atasnya (dalam pixel).
    """
    st.markdown(
        f"""
        <div class="section-heading" style="margin-top: {margin_top}px;">
            <span class="msi">{icon}</span>
            <span>{text}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def footer_box(html_content: str):
    """
    Menampilkan kotak catatan kecil di bagian bawah halaman (biasanya untuk sumber dataset/disclaimer).
    Parameter:
    - html_content: Teks catatan (bisa berisi HTML).
    """
    st.markdown(
        f"""
        <div class="footer-box">
            <span class="msi">info</span>
            <div>{html_content}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )