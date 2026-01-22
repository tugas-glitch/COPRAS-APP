import streamlit as st

# =========================
# SIDEBAR (NON-STEP)
# =========================
with st.sidebar:
    st.title("📊 SPK COPRAS")

    st.markdown("### Alur Aplikasi")
    st.page_link("pages/1_Input_Data.py", label="1️⃣ Input Data")
    st.page_link("pages/2_Hasil_Ranking.py", label="2️⃣ Ranking")
    st.page_link("pages/3_Detail_Proses.py", label="3️⃣ Detail Proses")
    st.page_link("pages/5_Sensitivity_Analysis.py", label="4️⃣ Sensitivity")
    st.page_link("pages/6_Summary.py", label="5️⃣ Summary")
    st.page_link("pages/7_Export.py", label="6️⃣ Export")

    st.markdown("---")
    st.markdown("### Informasi")
    st.page_link("pages/4_Tentang_COPRAS.py", label="ℹ️ Tentang COPRAS")

    st.markdown("---")
    st.caption("© SPK COPRAS")

# =========================
# HEADER (TANPA STEP)
# =========================
st.title("Tentang Metode COPRAS")
st.caption("Informasi metode pengambilan keputusan multikriteria")

# =========================
# KONTEN
# =========================
st.header("Pengertian")

st.write("""
**COPRAS (Complex Proportional Assessment)** adalah salah satu metode *Multi-Criteria Decision Making (MCDM)* 
yang digunakan untuk menentukan alternatif terbaik berdasarkan beberapa kriteria
yang memiliki bobot kepentingan berbeda.
""")

st.write("""
Metode ini mempertimbangkan hubungan proporsional antar kriteria sehingga mampu memberikan
peringkat alternatif secara objektif dan sistematis.
""")

# =========================
# TUJUAN
# =========================
st.header("Tujuan Penggunaan COPRAS")

st.markdown("""
- Membantu pengambilan keputusan secara objektif  
- Mengurangi subjektivitas pengambil keputusan  
- Menghasilkan peringkat alternatif secara otomatis  
- Mempermudah proses evaluasi  
- Memberikan transparansi proses perhitungan  
""")

# =========================
# LANGKAH-LANGKAH
# =========================
st.header("Langkah-langkah Metode COPRAS")

st.markdown("""
1. Menentukan kriteria penilaian  
2. Menentukan bobot masing-masing kriteria  
3. Menentukan alternatif  
4. Memberikan nilai pada setiap alternatif  
5. Melakukan normalisasi nilai  
6. Menghitung skor utilitas  
7. Mengurutkan alternatif (ranking)  
8. Menentukan alternatif terbaik  
""")

# =========================
# RUMUS
# =========================
st.header("Rumus yang Digunakan")

st.markdown("""
**Skor Dasar:**  
Skor = Σ (Nilai Kriteria × Bobot Kriteria)

**Skor Akhir:**  
Skor Akhir = Skor Dasar × Faktor Kompleksitas
""")

# =========================
# COST & BENEFIT
# =========================
st.header("Tipe Kriteria")

st.markdown("""
Dalam aplikasi ini, kriteria diklasifikasikan sebagai berikut:

- **Biaya** → COST (semakin kecil semakin baik)  
- **Waktu** → COST (semakin kecil semakin baik)  
- **Kualitas** → BENEFIT (semakin besar semakin baik)  
- **Reputasi** → BENEFIT (semakin besar semakin baik)  
""")

# =========================
# KELEBIHAN
# =========================
st.header("Kelebihan Metode COPRAS")

st.markdown("""
- Mudah dipahami dan diterapkan  
- Menghasilkan peringkat yang jelas  
- Transparan dalam proses perhitungan  
- Cocok untuk sistem pendukung keputusan  
- Banyak digunakan dalam penelitian akademik  
""")

# =========================
# KEKURANGAN
# =========================
st.header("Kekurangan Metode COPRAS")

st.markdown("""
- Sangat bergantung pada penentuan bobot  
- Masih mengandung unsur subjektivitas  
- Membutuhkan validasi dari pengambil keputusan  
""")

# =========================
# PENUTUP
# =========================
st.header("Penutup")

st.write("""
Aplikasi ini dikembangkan sebagai **Sistem Pendukung Keputusan (SPK)** berbasis metode COPRAS
untuk membantu proses pemilihan vendor secara objektif, sistematis, dan transparan.
""")

st.info("ℹ️ Halaman ini bersifat informatif dan dapat diakses kapan saja.")
