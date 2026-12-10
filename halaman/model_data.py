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
        badge="MODEL & DATA",
        title="Di Balik Layar Prediksi",
        subtitle_html=(
            "Penjelasan singkat tentang dataset, fitur, algoritma, dan "
            "pendekatan yang dipakai untuk melatih model prediksi harga."
        ),
        icon="memory",
    )

    # Penjelasan dataset yang digunakan
    _card("Dataset", "database",
          """
          <ul>
            <li><b>Sumber:</b> Kaggle — <i>Used Car Price Prediction Dataset</i>
                (<code>taeefnajib/used-car-price-prediction-dataset</code>).</li>
            <li><b>Target:</b> <code>price</code> (USD) — harga mobil bekas.</li>
            <li><b>Bahasa data:</b> campuran numerik dan kategorikal.</li>
            <li><b>Praproses:</b> pembersihan kolom, encoding kategori,
                penanganan outlier, dan transformasi target <code>log1p</code>.</li>
          </ul>
          """)

    # Penjelasan fitur-fitur yang masuk ke model
    _card("Fitur yang Digunakan", "list",
          """
          <table style="width:100%; border-collapse: collapse; font-size: 0.9rem;">
            <thead>
              <tr style="color:#7dd3fc; text-align:left;">
                <th style="padding:6px 8px; border-bottom:1px solid #334155;">Fitur</th>
                <th style="padding:6px 8px; border-bottom:1px solid #334155;">Tipe</th>
                <th style="padding:6px 8px; border-bottom:1px solid #334155;">Keterangan</th>
              </tr>
            </thead>
            <tbody>
              <tr><td style="padding:6px 8px;"><code>brand</code></td><td>kategorikal</td><td>Merek mobil</td></tr>
              <tr><td style="padding:6px 8px;"><code>model_year</code></td><td>numerik</td><td>Tahun produksi</td></tr>
              <tr><td style="padding:6px 8px;"><code>car_age</code></td><td>turunan</td><td>tahun_acuan − model_year</td></tr>
              <tr><td style="padding:6px 8px;"><code>milage</code></td><td>numerik</td><td>Jarak tempuh (miles)</td></tr>
              <tr><td style="padding:6px 8px;"><code>horsepower</code></td><td>numerik</td><td>Tenaga mesin (HP)</td></tr>
              <tr><td style="padding:6px 8px;"><code>fuel_type</code></td><td>kategorikal</td><td>Jenis bahan bakar</td></tr>
              <tr><td style="padding:6px 8px;"><code>transmission_clean</code></td><td>kategorikal</td><td>Transmisi (sudah dibersihkan)</td></tr>
              <tr><td style="padding:6px 8px;"><code>accident</code></td><td>kategorikal</td><td>Riwayat kecelakaan</td></tr>
            </tbody>
          </table>
          """)

    # Penjelasan algoritma dan bagaimana model memproses data
    _card("Algoritma", "psychology",
          """
          <ul>
            <li><b>Model:</b> <code>GradientBoostingRegressor</code> dari scikit-learn.</li>
            <li><b>Transformasi target:</b> <code>log1p(price)</code> untuk
                mengurangi skewness, kemudian dikembalikan dengan
                <code>expm1</code> saat prediksi.</li>
            <li><b>Preprocessing:</b> pipeline <code>ColumnTransformer</code>
                (One-Hot Encoding untuk kategorikal, scaling untuk numerik).</li>
            <li><b>Artefak:</b> disimpan sebagai
                <code>model_harga_mobil.joblib</code> dan
                <code>opsi_form_web.joblib</code>.</li>
          </ul>
          """)

    # Metrik evaluasi model
    _card("Evaluasi Model", "analytics",
          """
          <p>Model dievaluasi pada data uji menggunakan metrik regresi standar:
          <b>MAE</b>, <b>RMSE</b>, dan <b>R²</b>. Karena target ditransformasi
          dengan <code>log1p</code>, prediksi dikembalikan ke skala asli
          (<code>expm1</code>) sebelum menghitung metrik agar hasilnya
          interpretable dalam satuan USD.</p>
          <p><i>Jika kamu menyimpan plot feature importance atau residual plot
          dari notebook, letakkan sebagai <code>feature_importance.png</code>
          di root proyek dan tampilkan di sini dengan
          <code>st.image("feature_importance.png")</code>.</i></p>
          """)

    footer_box(
        "Detail dataset lengkap bisa dilihat langsung di "
        "<a href='https://www.kaggle.com/datasets/taeefnajib/used-car-price-prediction-dataset' "
        "target='_blank' style='color:#7dd3fc;'>halaman Kaggle</a>."
    )