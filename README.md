<img width="1366" height="641" alt="TAMPILAN DARK" src="https://github.com/user-attachments/assets/0beb2dac-0b96-4533-aa14-c236b31c9c6a" />

# 📊 SPK COPRAS — Sistem Pendukung Keputusan Pemilihan Vendor

Aplikasi **Sistem Pendukung Keputusan (SPK)** berbasis **Python & Streamlit** yang mengimplementasikan metode **COPRAS (Complex Proportional Assessment)** untuk membantu menentukan **vendor terbaik** berdasarkan beberapa kriteria dan bobot kepentingan.

Aplikasi ini dirancang **tanpa database**, mudah dijalankan, dan cocok untuk **studi kasus akademik**, **demo**, maupun **laporan tugas akhir**.

---

## ✨ Fitur Utama

- ✅ Input data vendor **manual**

- ✅ Import data dari **file Excel (format bebas)**

- ✅ Download **contoh format Excel**

- ✅ Bobot kriteria **bebas & auto-normalisasi**

- ✅ Perhitungan COPRAS otomatis

- ✅ Hasil **ranking vendor**

- ✅ Detail proses perhitungan

- ✅ Sensitivity Analysis (analisis sensitivitas bobot)

- ✅ Summary hasil keputusan

- ✅ **Export laporan PDF informatif**

- ✅ Tombol **reset aplikasi**

- ✅ Halaman **Tentang COPRAS** (bebas diakses kapan saja)

---

## 🧠 Kriteria yang Digunakan

| Kriteria   | Tipe     | Keterangan                          |

|-----------|----------|-------------------------------------|
| Biaya     | Cost     | Semakin kecil semakin baik           |

| Waktu     | Cost     | Semakin cepat semakin baik           |

| Kualitas  | Benefit  | Semakin besar semakin baik           |

| Reputasi  | Benefit  | Semakin besar semakin baik           |

---

## 🛠️ Teknologi yang Digunakan

- Python 3.11+

- Streamlit

- Pandas

- ReportLab (export PDF)

- OpenPyXL (Excel)

---

## 📁 Struktur Folder

copras-app/

│

├── app.py # Home / Landing Page

├── pages/

│ ├── 1_Input_Data.py # Input data & bobot

│ ├── 2_Hasil_Ranking.py # Ranking vendor

│ ├── 3_Detail_Proses.py # Detail perhitungan

│ ├── 4_Tentang_COPRAS.py # Penjelasan metode COPRAS

│ ├── 5_Sensitivity_Analysis.py

│ ├── 6_Summary.py # Ringkasan hasil

│ └── 7_Export.py # Export PDF & reset

└── README.md

---

## ▶️ Cara Menjalankan Aplikasi

### 1️⃣ Clone Repository

```bash

git clone https://github.com/USERNAME/spk-copras-streamlit.git

cd spk-copras-streamlit

### 2️⃣ Install Dependency

```bash

pip install -r requirements.txt

### 3️⃣ Jalankan Aplikasi

```bash

streamlit run app.py

  Aplikasi akan terbuka di browser:

  http://localhost:8501

---

## 📄 Contoh Format Excel

Aplikasi menyediakan tombol Download Contoh Excel langsung dari halaman Input Data.
Kolom Excel tidak harus urut dan nama kolom fleksibel (akan dideteksi otomatis).

Contoh kolom:

Nama Vendor | Biaya | Kualitas | Waktu | Reputasi | Kompleksitas

---

## 📤 Export Laporan

Aplikasi dapat menghasilkan laporan PDF otomatis yang berisi:

Judul laporan

Deskripsi metode COPRAS

Bobot kriteria

Tabel ranking vendor

Kesimpulan vendor terbaik

File PDF siap digunakan

---

## 📌 Catatan

Aplikasi tidak menggunakan database

Semua data disimpan sementara di session

Cocok untuk demo & pengujian metode

---

## 👨‍💻 Author

Dikembangkan sebagai proyek Sistem Pendukung Keputusan (SPK)
dengan metode COPRAS (Complex Proportional Assessment).

DESMALA

