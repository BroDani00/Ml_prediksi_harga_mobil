import streamlit as st

from ui_shared import hero_card, section_heading, footer_box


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
        badge="TENTANG WEBSITE",
        title="Apa Itu Garage ML Predictor?",
        subtitle_html=(
            "Website ini adalah demo <b>machine learning end-to-end</b> yang "
            "memprediksi harga mobil bekas berdasarkan spesifikasi kendaraan. "
            "Dibangun dengan Streamlit dan model <b>Gradient Boosting Regressor</b>."
        ),
        icon="info",
    )

    _card("Latar Belakang", "lightbulb",
          "<p>Menentukan harga jual mobil bekas sering kali subjektif dan "
          "bergantung pada pengalaman penjual. Proyek ini mencoba mendekati "
          "masalah tersebut dengan pendekatan berbasis data: melatih model "
          "regresi pada dataset publik untuk memberikan estimasi harga yang "
          "konsisten dan transparan.</p>")

    _card("Cara Menggunakan", "touch_app",
          """
          <ol>
            <li>Buka halaman <b>Prediksi</b> dari menu navigasi.</li>
            <li>Isi spesifikasi kendaraan: merek, tahun, jarak tempuh,
                tenaga mesin, bahan bakar, transmisi, dan riwayat kecelakaan.</li>
            <li>Klik tombol <b>Hitung Estimasi Harga Sekarang</b>.</li>
            <li>Sistem akan menampilkan estimasi harga dalam <b>USD</b> dan
                <b>IDR</b> (± kurs referensi Rp16.000/$).</li>
            <li>Buka expander <i>Detail Fitur</i> untuk melihat data yang
                diproses model.</li>
          </ol>
          """)

    _card("Fitur Utama", "star",
          """
          <ul>
            <li>🎯 Prediksi instan tanpa reload halaman.</li>
            <li>💵 Dual currency: USD dan IDR.</li>
            <li>🧠 Model Gradient Boosting dengan target <code>log1p</code>.</li>
            <li>📊 Transparansi fitur: pengguna bisa melihat input yang diproses.</li>
            <li>📱 Tampilan responsif & modern (glassmorphism).</li>
          </ul>
          """)

    _card("Disclaimer", "warning",
          "<p>Hasil prediksi bersifat <b>estimasi statistik</b> berdasarkan data "
          "historis. Harga aktual di pasar dapat berbeda karena faktor kondisi "
          "fisik, lokasi, kelengkapan dokumen, dan negosiasi. Gunakan hasil ini "
          "sebagai referensi awal, bukan patokan final.</p>")

    footer_box(
        "Ingin tahu detail teknis model dan dataset? Kunjungi halaman "
        "<b>Model &amp; Data</b>."
    )