<img width="1366" height="641" alt="TAMPILAN DARK" src="https://github.com/user-attachments/assets/98d7590f-d707-47d6-8fed-5d106c8c77bd" />

# SPK COPRAS — Sistem Pendukung Keputusan Pemilihan Vendor

Aplikasi Sistem Pendukung Keputusan (SPK) berbasis Python dan Streamlit yang mengimplementasikan metode COPRAS (Complex Proportional Assessment) untuk menentukan vendor terbaik berdasarkan beberapa kriteria dan bobot kepentingan.

Aplikasi ini dibuat tanpa database dan cocok digunakan untuk studi kasus akademik, tugas kuliah, dan demonstrasi metode SPK.

---

## Fitur Aplikasi

- Input data vendor secara manual

- Import data vendor dari file Excel (format fleksibel)

- Download contoh format Excel

- Bobot kriteria bebas dengan auto-normalisasi

- Perhitungan metode COPRAS otomatis

- Hasil ranking vendor

- Detail proses perhitungan

- Sensitivity Analysis

- Ringkasan hasil keputusan

- Export laporan PDF

- Tombol reset aplikasi

- Halaman informasi tentang metode COPRAS

---

## Kriteria Penilaian

Biaya      : Cost (semakin kecil semakin baik)  

Waktu      : Cost (semakin kecil semakin baik)  

Kualitas   : Benefit (semakin besar semakin baik)  

Reputasi   : Benefit (semakin besar semakin baik)

---

## Teknologi yang Digunakan

- Python 3.11+

- Streamlit

- Pandas

- OpenPyXL

- ReportLab

---

## Struktur Folder

copras-app/

│

├── app.py

├── pages/

│   ├── 1_Input_Data.py

│   ├── 2_Hasil_Ranking.py

│   ├── 3_Detail_Proses.py

│   ├── 4_Tentang_COPRAS.py

│   ├── 5_Sensitivity_Analysis.py

│   ├── 6_Summary.py

│   └── 7_Export.py

│

├── requirements.txt

└── README.md

---

## Cara Menjalankan Aplikasi

1. Clone repository
   git clone https://github.com/

2. Masuk ke folder project
   cd spk-copras-streamlit

3. Install dependency
   pip install -r requirements.txt

4. Jalankan aplikasi
   streamlit run app.py

Aplikasi akan berjalan di browser pada alamat:
http://localhost:8501

---

## Format Excel

Aplikasi mendukung format Excel fleksibel.

Kolom yang diperlukan:

Nama Vendor  

Biaya  

Kualitas  

Waktu  

Reputasi  

Kompleksitas  

Urutan kolom bebas, nama kolom akan dikenali otomatis.

---

## Export Laporan

Aplikasi dapat menghasilkan laporan PDF yang berisi:

- Penjelasan metode COPRAS

- Bobot kriteria

- Tabel ranking vendor

- Kesimpulan vendor terbaik

---

## Tujuan Pengembangan

Aplikasi ini dikembangkan sebagai media pembelajaran dan implementasi metode COPRAS dalam Sistem Pendukung Keputusan untuk pemilihan vendor.

---

## Lisensi

Proyek ini bersifat open source dan dapat digunakan untuk keperluan akademik.
