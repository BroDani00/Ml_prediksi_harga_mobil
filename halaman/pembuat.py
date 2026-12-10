import streamlit as st
import pandas as pd

from ui_shared import hero_card, footer_box, section_heading


def _card(title, icon, body_html):
    # Fungsi pembantu untuk membuat kotak konten statis (Content Card)
    st.markdown(
        f"""
        <div class="content-card">
            <h3><span class="msi">{icon}</span> {title}</h3>
            {body_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render():
    hero_card(
        badge="TIM PENGEMBANG",
        title="Tentang Developer",
        subtitle_html=(
            "Website ini dikembangkan sebagai bagian project <b>Machine Learning</b>"
            "Berikut adalah tim di balik "
            "pembuatan aplikasi ini."
        ),
        icon="groups",
    )

    section_heading("Anggota Kelompok", icon="group", margin_top=20)

    # ── Data Anggota Tim ──
    # Data ini disimpan dalam list of dictionaries lalu diubah menjadi DataFrame
    data_anggota = [
        {"Nama": "Muhammad Alfarizi", "NIM": "43050240050", "Peran": "Data Scientist", "Email": "email1@kamu.com", "GitHub": "github.com/user1", "LinkedIn": "linkedin.com/in/user1"},
        {"Nama": "Muhtaji Ramadani", "NIM": "43050240037", "Peran": "Machine Learning Engineer", "Email": "email2@kamu.com", "GitHub": "github.com/user2", "LinkedIn": "linkedin.com/in/user2"},
        {"Nama": "Lazima Linar Priyagi", "NIM": "43050240053", "Peran": "Data Analyst", "Email": "email3@kamu.com", "GitHub": "github.com/user3", "LinkedIn": "linkedin.com/in/user3"},
        {"Nama": "Muhammad Farich", "NIM": "43050240055", "Peran": "Backend Developer", "Email": "email4@kamu.com", "GitHub": "github.com/user4", "LinkedIn": "linkedin.com/in/user4"},
        {"Nama": "Muftia Ayu Khoirunnisa", "NIM": "43050240041", "Peran": "UI/UX Designer", "Email": "email5@kamu.com", "GitHub": "github.com/user5", "LinkedIn": "linkedin.com/in/user5"},
    ]

    df_anggota = pd.DataFrame(data_anggota)

    # Menampilkan tabel menggunakan st.dataframe agar rapi dan interaktif
    st.dataframe(
        df_anggota,
        use_container_width=True,
        hide_index=True,
        # Konfigurasi kolom: mengubah link teks panjang menjadi tombol yang bisa diklik
        column_config={
            "Nama": st.column_config.TextColumn("Nama Lengkap", width="medium"),
            "NIM": st.column_config.TextColumn("NIM", width="small"),
            "Peran": st.column_config.TextColumn("Peran", width="medium"),
            "Email": st.column_config.LinkColumn("Email", display_text="Kirim Email", width="small"),
            "GitHub": st.column_config.LinkColumn("GitHub", display_text="Kunjungi", width="small"),
            "LinkedIn": st.column_config.LinkColumn("LinkedIn", display_text="Kunjungi", width="small"),
        }
    )

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Penjelasan teknologi yang digunakan dalam proyek
    _card("Teknologi yang Digunakan", "build",
          """
          <ul>
            <li><b>Python</b> — bahasa pemrograman utama.</li>
            <li><b>scikit-learn</b> — pelatihan model Gradient Boosting.</li>
            <li><b>pandas &amp; numpy</b> — manipulasi data.</li>
            <li><b>joblib</b> — serialisasi model.</li>
            <li><b>Streamlit</b> — framework web antarmuka.</li>
            <li><b>streamlit-option-menu</b> — navigasi halaman.</li>
          </ul>
          """)

    footer_box(
        "Terima kasih sudah mencoba website ini. Saran dan masukan sangat "
        "dihargai — silakan hubungi salah satu anggota tim di atas."
    )