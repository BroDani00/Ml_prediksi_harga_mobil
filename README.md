# 🚘 Prediksi Harga Mobil Bekas

Aplikasi web interaktif untuk mengestimasi harga pasar mobil bekas berdasarkan spesifikasi kendaraan menggunakan algoritma **Gradient Boosting Regressor** dengan transformasi target `log1p`.

Aplikasi dikembangkan menggunakan **Python** dan **Streamlit**, serta menyediakan antarmuka multi-halaman yang modern dan dapat diakses melalui browser.

---

## 📋 Daftar Isi

- [✨ Fitur](#-fitur)
- [🚀 Demo](#-demo)
- [🛠️ Teknologi](#️-teknologi)
- [📁 Struktur Project](#-struktur-project)
- [💻 Instalasi Lokal](#-instalasi-lokal)
- [▶️ Menjalankan Aplikasi](#️-menjalankan-aplikasi)
- [📖 Cara Penggunaan](#-cara-penggunaan)
- [🤖 Detail Model Machine Learning](#-detail-model-machine-learning)
- [🔧 Troubleshooting](#-troubleshooting)
- [📊 Sumber Dataset](#-sumber-dataset)
- [⚠️ Disclaimer](#️-disclaimer)

---

## ✨ Fitur

Aplikasi ini menyediakan beberapa fitur utama untuk membantu pengguna memperoleh estimasi harga mobil bekas berdasarkan spesifikasi kendaraan.

- **Estimasi Harga Instan** — Menghasilkan estimasi harga mobil bekas dalam USD dan IDR dengan asumsi kurs sekitar Rp16.000/USD.
- **Form Input Kendaraan** — Menyediakan berbagai pilihan spesifikasi kendaraan, meliputi merek, tahun produksi, jarak tempuh, tenaga mesin, jenis bahan bakar, tipe transmisi, dan riwayat kecelakaan.
- **Multi-Halaman** — Dilengkapi dengan halaman **Prediksi**, **Tentang**, **Model & Data**, dan **Tim Pengembang**.
- **Antarmuka Modern** — Menggunakan desain UI modern dengan efek *glassmorphism*, animasi halus, dan *background gradient* CSS yang ringan dan futuristik tanpa menggunakan gambar.
- **Transparansi Data** — Pengguna dapat melihat detail fitur dan data kendaraan yang diproses oleh model Machine Learning.
- **Responsif** — Tampilan aplikasi dirancang agar dapat digunakan melalui berbagai ukuran layar.
- **Prediksi Otomatis** — Proses preprocessing dan prediksi dilakukan melalui pipeline Machine Learning yang telah dilatih sebelumnya.

---

## 🚀 Demo

> Ganti URL berikut setelah aplikasi berhasil dipublikasikan.

**Live Demo:**

`https://<username>-prediksi-harga-mobile-app.streamlit.app`

---

## 🛠️ Teknologi

Berikut merupakan teknologi dan library utama yang digunakan dalam pengembangan aplikasi.

| Komponen | Versi | Keterangan |
|---|---|---|
| Python | 3.10–3.12 | Bahasa pemrograman utama |
| Streamlit | 1.40.0 | Framework untuk membangun aplikasi web interaktif |
| streamlit-option-menu | 0.4.0 | Navigasi sidebar kustom |
| scikit-learn | 1.5.2 / 1.6.1 | Library Machine Learning |
| joblib | 1.4.2 | Serialisasi dan pemuatan model |
| pandas | 2.x | Manipulasi dan pengolahan data |
| NumPy | 1.x / 2.x | Komputasi numerik |

> ⚠️ **Catatan Kompatibilitas**
>
> Versi `scikit-learn` harus disesuaikan dengan versi yang digunakan ketika model dilatih.
>
> Project ini menggunakan `scikit-learn==1.6.1`. Sesuaikan versi tersebut di `requirements.txt` jika model gagal dimuat.
>
> Perbedaan versi dapat menyebabkan masalah ketika memuat model `.joblib`, termasuk error terkait struktur internal seperti `_RemainderColsList`.

---

## 📁 Struktur Project

Berikut adalah struktur direktori project:

```text
prediksi-harga-mobile/
│
├── app.py                        # Entry point + Navbar + Routing
├── ui_shared.py                  # CSS global, background, dan komponen reusable
│
├── halaman/                      # Folder modul halaman
│   ├── __init__.py
│   ├── prediksi.py                # Isi form + hasil prediksi
│   ├── tentang.py                 # Halaman penjelasan website
│   ├── model_data.py              # Halaman info model & dataset
│   └── pembuat.py                 # Halaman profil tim pembuat
│
├── model_harga_mobil.joblib       # Model ML terlatih (Pipeline + Regressor)
├── opsi_form_web.joblib           # Metadata opsi form dan tahun acuan
├── requirements.txt               # Daftar dependencies Python
├── .gitignore                     # File dan direktori yang diabaikan Git
└── README.md                      # Dokumentasi project
```

### Deskripsi File

| File / Direktori | Fungsi |
|---|---|
| `app.py` | Menjalankan aplikasi web, menangani navigasi sidebar, dan routing antarhalaman. |
| `ui_shared.py` | Menyimpan CSS kustom (glassmorphism, gradient background) dan komponen UI reusable. |
| `halaman/` | Folder yang berisi modul-modul untuk setiap halaman (Prediksi, Tentang, Model, Pembuat). |
| `model_harga_mobil.joblib` | Menyimpan model Machine Learning beserta preprocessing pipeline yang telah dilatih. |
| `opsi_form_web.joblib` | Menyimpan metadata pilihan form, seperti merek, bahan bakar, transmisi, riwayat kecelakaan, dan tahun acuan. |
| `requirements.txt` | Menyimpan daftar library dan versi yang dibutuhkan. |
| `.gitignore` | Mengatur file atau direktori yang tidak perlu dimasukkan ke repository. |
| `README.md` | Menyediakan dokumentasi mengenai project. |

---

## 💻 Instalasi Lokal

### Prasyarat

Sebelum menjalankan aplikasi, pastikan perangkat telah memiliki:

- Python versi **3.10–3.12** (disarankan Python 3.12).
- `pip` (Python Package Installer).
- Git.

### Langkah Instalasi

#### 1. Clone Repository

Unduh repository project menggunakan perintah berikut:

```bash
git clone https://github.com/<username>/prediksi-harga-mobile.git
```

#### 2. Masuk ke Direktori Project

```bash
cd prediksi-harga-mobile
```

#### 3. Buat Virtual Environment

Virtual environment digunakan untuk mengisolasi dependencies project agar tidak bercampur dengan library Python lainnya.

```bash
python -m venv venv
```

#### 4. Aktifkan Virtual Environment

**Linux/macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

#### 5. Install Dependencies

Perbarui `pip` dan install seluruh library yang dibutuhkan:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Setelah proses instalasi selesai, seluruh dependencies yang dibutuhkan aplikasi sudah tersedia di dalam virtual environment.

> 💡 **Tips:** Jika proses instalasi library memerlukan kompilasi dari source karena wheel tidak tersedia untuk versi Python yang digunakan, pastikan compiler dan Python development headers sudah terpasang.

---

## ▶️ Menjalankan Aplikasi

Setelah seluruh dependencies berhasil diinstal, jalankan aplikasi menggunakan perintah berikut:

```bash
streamlit run app.py
```

Streamlit akan menjalankan aplikasi pada server lokal dan menyediakan alamat yang dapat dibuka melalui browser.

**Alamat aplikasi:**

```text
http://localhost:8501
```

### Opsi Tambahan

#### 1. Menggunakan Port Khusus

Jika ingin menjalankan aplikasi menggunakan port selain port default `8501`, gunakan:

```bash
streamlit run app.py --server.port 8502
```

#### 2. Mengakses Aplikasi Melalui Jaringan Lokal

Untuk memungkinkan perangkat lain dalam jaringan lokal mengakses aplikasi, gunakan:

```bash
streamlit run app.py --server.address 0.0.0.0
```

#### 3. Verifikasi Model Sebelum Menjalankan Aplikasi

Sebelum menjalankan aplikasi, pengguna dapat memastikan bahwa model Machine Learning dan metadata berhasil dimuat serta dapat digunakan untuk melakukan prediksi.

Jalankan perintah berikut melalui terminal:

```bash
python -c "
import joblib
import pandas as pd

# Memuat model dan metadata
m = joblib.load('model_harga_mobil.joblib')
o = joblib.load('opsi_form_web.joblib')

# Membuat data pengujian
df = pd.DataFrame([{
    'brand': o['brands'][0],
    'model_year': 2019,
    'car_age': 7,
    'milage': 35000.0,
    'horsepower': 220.0,
    'fuel_type': o['fuel_types'][0],
    'transmission_clean': o['transmissions'][0],
    'accident': o['accidents'][0]
}])

# Melakukan prediksi
print('Pred log:', m.predict(df))
"
```

**Output yang diharapkan:**

```text
Pred log: [10.77031019]
```

Jika output sesuai dengan hasil yang diharapkan, berarti model berhasil dimuat dan dapat menghasilkan prediksi menggunakan data pengujian tersebut.

---

## 📖 Cara Penggunaan

Berikut langkah-langkah untuk menggunakan aplikasi Prediksi Harga Mobil Bekas.

### 1. Membuka Aplikasi

Jalankan aplikasi menggunakan Streamlit, kemudian buka alamat aplikasi melalui browser.

### 2. Navigasi Halaman

Gunakan menu di sidebar sebelah kiri untuk berpindah antarhalaman:

| Halaman | Deskripsi |
|---|---|
| **Prediksi** | Halaman utama untuk menghitung estimasi harga kendaraan. |
| **Tentang** | Penjelasan mengenai website. |
| **Model & Data** | Informasi teknis seputar Machine Learning yang digunakan. |
| **Pembuat** | Profil tim yang mengembangkan website. |

### 3. Mengisi Spesifikasi Kendaraan

Pada halaman **Prediksi**, masukkan spesifikasi kendaraan melalui form yang tersedia.

| Input | Keterangan |
|---|---|
| Merek Mobil | Memilih merek mobil dari daftar yang tersedia. |
| Tahun Produksi | Memilih tahun produksi kendaraan, mulai dari 1990 hingga 2026. |
| Jarak Tempuh | Memasukkan jarak tempuh kendaraan dalam satuan mil. |
| Tenaga Mesin | Memasukkan tenaga mesin dalam satuan Horsepower (HP). |
| Jenis Bahan Bakar | Memilih jenis bahan bakar, seperti Gasoline, Diesel, Hybrid, dan lainnya. |
| Tipe Transmisi | Memilih jenis transmisi, seperti Automatic, Manual, dan lainnya. |
| Riwayat Kecelakaan | Memilih informasi riwayat kecelakaan kendaraan. |

### 4. Menghitung Estimasi Harga

Setelah seluruh spesifikasi kendaraan diisi, klik tombol:

**🚀 Hitung Estimasi Harga Sekarang**

Aplikasi akan memproses data kendaraan dan mengirimkannya ke model Machine Learning untuk menghasilkan estimasi harga.

### 5. Melihat Hasil Prediksi

Hasil estimasi harga akan ditampilkan dalam dua mata uang:

- 💵 **USD (United States Dollar)** — Estimasi harga kendaraan dalam Dolar Amerika.
- 🇮🇩 **IDR (Indonesian Rupiah)** — Estimasi harga kendaraan dalam Rupiah dengan asumsi kurs konversi sekitar Rp16.000/USD.

### 6. Melihat Detail Fitur yang Diproses Model

Pengguna dapat membuka bagian:

**🔍 Lihat Detail Fitur yang Diproses Model**

Bagian ini menampilkan informasi spesifikasi kendaraan yang digunakan sebagai input model Machine Learning.

---

## 🤖 Detail Model Machine Learning

Aplikasi ini menggunakan algoritma regresi untuk memperkirakan harga mobil bekas berdasarkan karakteristik dan spesifikasi kendaraan.

### 1. Algoritma yang Digunakan

**Gradient Boosting Regressor**

Gradient Boosting Regressor merupakan algoritma Machine Learning berbasis *ensemble learning* yang membangun sejumlah model prediksi secara bertahap.

Setiap model baru berusaha memperbaiki kesalahan prediksi dari model sebelumnya sehingga menghasilkan model regresi yang lebih baik.

Algoritma ini digunakan untuk mempelajari hubungan antara karakteristik kendaraan dengan harga mobil bekas berdasarkan data historis yang tersedia.

### 2. Transformasi Target

Dalam proses training, variabel target berupa harga mobil ditransformasikan menggunakan fungsi:

```python
log1p()
```

Transformasi ini digunakan untuk membantu menangani distribusi harga yang memiliki kemencengan (*skewness*).

Setelah model menghasilkan prediksi, hasil tersebut dikembalikan ke skala harga asli menggunakan:

```python
expm1()
```

Dengan demikian, hasil prediksi dapat ditampilkan dalam bentuk nilai harga yang lebih mudah dipahami pengguna.

### 3. Fitur Input Model

Model menggunakan delapan fitur sebagai variabel input dalam proses prediksi.

| Fitur | Tipe Data | Deskripsi |
|---|---|---|
| `brand` | Kategorikal | Merek mobil. |
| `model_year` | Numerik | Tahun produksi kendaraan. |
| `car_age` | Numerik | Umur mobil berdasarkan tahun acuan dikurangi tahun produksi. |
| `milage` | Numerik | Jarak tempuh kendaraan dalam mil. |
| `horsepower` | Numerik | Tenaga mesin dalam Horsepower (HP). |
| `fuel_type` | Kategorikal | Jenis bahan bakar kendaraan. |
| `transmission_clean` | Kategorikal | Jenis transmisi kendaraan. |
| `accident` | Kategorikal | Informasi riwayat kecelakaan kendaraan. |

### 4. Pipeline Preprocessing

Sebelum data diproses oleh algoritma Gradient Boosting Regressor, setiap fitur akan melewati tahapan preprocessing sesuai dengan jenis datanya.

#### Fitur Numerik

Fitur numerik digunakan sebagai input model melalui tahapan preprocessing yang telah ditentukan dalam pipeline.

#### Fitur Kategorikal

Fitur kategorikal diproses menggunakan metode **OneHotEncoder** untuk mengubah nilai kategorikal menjadi representasi numerik yang dapat diproses oleh model.

#### Pipeline Model

Seluruh tahapan preprocessing dan algoritma Gradient Boosting Regressor dibungkus dalam satu objek **Pipeline** dari scikit-learn.

Pendekatan ini memungkinkan proses preprocessing dan prediksi dilakukan secara konsisten, baik ketika model dilatih maupun ketika digunakan untuk menghasilkan prediksi baru.

### 5. File Artefak Model

Model dan metadata disimpan dalam format `.joblib` agar dapat digunakan kembali tanpa harus melakukan training ulang setiap kali aplikasi dijalankan.

| File | Ukuran | Keterangan |
|---|---|---|
| `model_harga_mobil.joblib` | ~547 KB | Menyimpan pipeline preprocessing dan model Gradient Boosting Regressor yang telah dilatih. |
| `opsi_form_web.joblib` | ~945 B | Menyimpan metadata pilihan form dan tahun acuan. |

---

## 🔧 Troubleshooting

Berikut beberapa permasalahan yang mungkin terjadi ketika melakukan instalasi maupun menjalankan aplikasi.

| Error / Permasalahan | Kemungkinan Penyebab | Solusi |
|---|---|---|
| `AttributeError: _RemainderColsList` | Ketidakcocokan versi scikit-learn ketika memuat model. | Gunakan versi scikit-learn yang sama dengan versi training, yaitu `1.6.1`. |
| `InconsistentVersionWarning` | Versi scikit-learn berbeda dengan versi ketika model disimpan. | Samakan versi scikit-learn dengan lingkungan training. |
| `ModuleNotFoundError: No module named 'joblib'` | Library joblib belum terinstal atau virtual environment belum aktif. | Aktifkan virtual environment dan jalankan `pip install -r requirements.txt`. |
| `FileNotFoundError: model_harga_mobil.joblib` | File model tidak ditemukan. | Pastikan file model tersedia di direktori project. |
| Model prediction error terkait ABI | Ketidakcocokan versi library atau binary dependency. | Periksa kompatibilitas versi NumPy, pandas, dan scikit-learn. |
| Streamlit meminta email onboarding | Streamlit baru pertama kali dijalankan. | Ikuti instruksi onboarding atau tekan Enter jika ingin melewatinya. |
| `use_container_width deprecated` | Menggunakan parameter Streamlit yang sudah deprecated. | Sesuaikan kode dengan API terbaru, misalnya `width="stretch"`. |
| Halaman kosong / duplikasi menu | Folder `pages/` bertabrakan dengan navigasi kustom. | Ganti nama folder `pages/` menjadi `halaman/` agar Streamlit tidak mendeteksinya sebagai multipage native. |

### Mengecek Versi Library

Untuk memastikan seluruh library menggunakan versi yang sesuai, jalankan perintah berikut:

```bash
python -c "
import sklearn
import streamlit
import pandas
import numpy

print('scikit-learn:', sklearn.__version__)
print('streamlit:', streamlit.__version__)
print('pandas:', pandas.__version__)
print('numpy:', numpy.__version__)
"
```

### Reset Virtual Environment

Jika terjadi masalah pada virtual environment atau instalasi dependencies, environment dapat dibuat ulang menggunakan langkah berikut.

**1. Nonaktifkan virtual environment:**

```bash
deactivate
```

**2. Hapus virtual environment lama:**

```bash
rm -rf venv
```

**3. Buat virtual environment baru:**

```bash
python -m venv venv
```

**4. Aktifkan kembali virtual environment:**

```bash
source venv/bin/activate
```

**5. Install ulang seluruh dependencies:**

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 📊 Sumber Dataset

Dataset yang digunakan dalam pengembangan model Machine Learning berasal dari Kaggle.

| Informasi | Detail |
|---|---|
| **Nama Dataset** | Used Car Price Prediction Dataset |
| **Kontributor** | taeefnajib |
| **Platform** | Kaggle |

**Link Dataset:**

[Used Car Price Prediction Dataset – Kaggle](https://www.kaggle.com/datasets/taeefnajib/used-car-price-prediction-dataset)

Dataset tersebut berisi informasi kendaraan bekas yang digunakan sebagai data historis untuk melatih model dalam mempelajari hubungan antara spesifikasi kendaraan dan harga jualnya.

Data historis tersebut menjadi dasar bagi model untuk menghasilkan estimasi harga berdasarkan spesifikasi kendaraan yang dimasukkan oleh pengguna.

---

## ⚠️ Disclaimer

Aplikasi ini dikembangkan untuk tujuan edukasi dan demonstrasi penerapan Machine Learning, khususnya dalam memprediksi harga mobil bekas menggunakan algoritma regresi.

Estimasi harga yang dihasilkan memiliki beberapa keterbatasan:

- Prediksi didasarkan pada data historis, bukan harga pasar secara real-time.
- Model tidak memperhitungkan kondisi fisik aktual kendaraan secara langsung.
- Model tidak secara langsung mempertimbangkan seluruh faktor eksternal yang dapat memengaruhi harga kendaraan.
- Hasil prediksi bukan pengganti penilaian atau appraisal dari tenaga profesional.
- Kurs konversi USD ke IDR yang digunakan merupakan asumsi dan bukan nilai tukar real-time.

Oleh karena itu, hasil estimasi sebaiknya digunakan sebagai referensi awal dan bukan sebagai satu-satunya dasar dalam mengambil keputusan jual beli kendaraan.

---

<p align="center">
  Dibuat dengan ❤️ menggunakan <b>Streamlit + scikit-learn</b>
</p>