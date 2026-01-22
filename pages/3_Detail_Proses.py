import streamlit as st
from utils.copras import hitung_copras

# =========================
# STEP LOCK
# =========================
if "step" not in st.session_state or st.session_state.step < 3:
    st.warning("Silakan lihat hasil ranking terlebih dahulu.")
    st.stop()

# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.title("📊 SPK COPRAS")
    st.page_link("app.py", label="🏠 Home")
    st.page_link("pages/1_Input_Data.py", label="1️⃣ Input Data")
    st.page_link("pages/2_Hasil_Ranking.py", label="2️⃣ Ranking")
    st.page_link("pages/3_Detail_Proses.py", label="3️⃣ Detail Proses")
    st.page_link("pages/5_Sensitivity_Analysis.py", label="4️⃣ Sensitivity")
    st.page_link("pages/6_Summary.py", label="5️⃣ Summary")
    st.page_link("pages/7_Export.py", label="6️⃣ Export")
    st.page_link("pages/4_Tentang_COPRAS.py", label="ℹ️ Tentang COPRAS")
    st.markdown("---")
    st.caption("© SPK COPRAS")
    
# =========================
# HEADER
# =========================
st.markdown('<div class="big-title">Detail Proses Perhitungan</div>', unsafe_allow_html=True)
st.caption("Step 3/6 — Detail Proses")
st.progress(50)

# =========================
# VALIDASI DATA
# =========================
if "vendors" not in st.session_state or len(st.session_state.vendors) == 0:
    st.error("Data vendor tidak ditemukan.")
    st.stop()

if "weights" not in st.session_state:
    st.error("Bobot tidak ditemukan.")
    st.stop()

vendors = st.session_state.vendors
weights = st.session_state.weights

# =========================
# INFO COST & BENEFIT
# =========================
st.header("Tipe Kriteria")

st.markdown("""
- **Biaya**: COST (semakin kecil semakin baik)  
- **Waktu**: COST (semakin kecil semakin baik)  
- **Kualitas**: BENEFIT (semakin besar semakin baik)  
- **Reputasi**: BENEFIT (semakin besar semakin baik)  
""")

# =========================
# RUMUS
# =========================
st.header("Rumus")

st.markdown("""
**Skor Dasar:**  
Skor = (Biaya × Bobot) + (Kualitas × Bobot) + (Waktu × Bobot) + (Reputasi × Bobot)

**Skor Akhir:**  
Skor Akhir = Skor Dasar × Faktor Kompleksitas
""")

# =========================
# HITUNG ULANG (AMAN)
# =========================
results = hitung_copras(vendors, weights)

# =========================
# DETAIL PER VENDOR
# =========================
st.header("Perhitungan Tiap Vendor")

for v in results:
    st.subheader(v["name"])

    st.markdown(f"""
    **Skor Dasar =**  
    ({v['biaya']} × {weights['biaya']}) +  
    ({v['kualitas']} × {weights['kualitas']}) +  
    ({v['waktu']} × {weights['waktu']}) +  
    ({v['reputasi']} × {weights['reputasi']})

    **Skor Dasar = {v['basic_score']}**

    **Skor Akhir =**  
    {v['basic_score']} × {v['complexity']}

    **Skor Akhir = {v['final_score']}**
    """)

# =========================
# NAVIGASI
# =========================
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    if st.button("⬅️ Kembali ke Ranking"):
        st.switch_page("pages/2_Hasil_Ranking.py")

with col2:
    if st.button("➡️ Lanjut ke Sensitivity"):
        st.session_state.step = 4
        st.switch_page("pages/5_Sensitivity_Analysis.py")
