import streamlit as st
from streamlit_option_menu import option_menu

from ui_shared import inject_css
from halaman import prediksi, tentang, model_data, pembuat

# Konfigurasi halaman utama Streamlit
st.set_page_config(
    page_title="Prediksi Harga Mobil Bekas",
    page_icon="🚘",
    layout="wide",
)

# Menyuntikkan CSS kustom untuk tampilan (font, warna, layout)
inject_css()

# ── Navigasi (Sidebar) ──────────────────────────────────────
with st.sidebar:
    # 1. Header / Logo Sidebar
    st.markdown(
        """
        <div style="text-align:center; padding: 30px 0 20px 0;">
            <div style="
                display:inline-flex; align-items:center; justify-content:center;
                width: 65px; height: 65px; border-radius: 18px;
                background: linear-gradient(135deg, rgba(239,68,68,0.2), rgba(56,189,248,0.2));
                border: 1px solid rgba(248,113,113,0.4);
                box-shadow: 0 8px 20px rgba(0,0,0,0.3);
                margin-bottom: 12px;
            ">
                <span class="msi msi-filled" style="font-size:2.2rem; color:#ffffff;">directions_car</span>
            </div>
            <h2 style="margin:0; color:#f8fafc; font-size:1.3rem; font-weight:700; letter-spacing:0.5px;">Garage ML</h2>
            <p style="margin:4px 0 0 0; color:#94a3b8; font-size:0.75rem; letter-spacing:1px; text-transform:uppercase;">Used Car Predictor</p>
            <hr style="border-color: rgba(148, 163, 184, 0.1); margin: 20px 0;">
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 2. Menu Navigasi
    # Menggunakan streamlit_option_menu untuk routing antar halaman
    selected = option_menu(
        menu_title=None,
        options=["Prediksi", "Tentang", "Model & Data", "Pembuat"],
        icons=["speedometer2", "info-circle", "cpu", "person-badge"],
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#38bdf8", "font-size": "20px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "4px 0px",
                "padding": "10px 15px",
                "border-radius": "12px",
                "color": "#cbd5e1",
                "background-color": "rgba(15, 23, 42, 0.4)",
                "border": "1px solid rgba(148, 163, 184, 0.05)",
            },
            "nav-link-hover": {"background-color": "rgba(56, 189, 248, 0.1)", "color": "#f8fafc"},
            "nav-link-selected": {
                "background": "linear-gradient(90deg, #ef4444 0%, #0284c7 100%)",
                "color": "#ffffff",
                "font-weight": "600",
                "box-shadow": "0 4px 15px rgba(239, 68, 68, 0.3)",
                "border": "1px solid rgba(248, 113, 113, 0.5)"
            },
        },
    )
    
    # 3. Footer Sidebar
    st.markdown(
        """
        <div style="margin-top: 50px; text-align: center; color: #64748b; font-size: 0.7rem; padding-bottom: 20px;">
            © 2024 Garage ML<br>Powered by Streamlit
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── Routing ─────────────────────────────────────────────────
# Memanggil fungsi render() dari masing-masing modul berdasarkan menu yang dipilih
if selected == "Prediksi":
    prediksi.render()
elif selected == "Tentang":
    tentang.render()
elif selected == "Model & Data":
    model_data.render()
elif selected == "Pembuat":
    pembuat.render()