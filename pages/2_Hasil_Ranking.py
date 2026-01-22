import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from utils.copras import hitung_copras

# =========================
# STEP LOCK
# =========================
if "step" not in st.session_state or st.session_state.step < 2:
    st.warning("Silakan input data terlebih dahulu.")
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
st.markdown('<div class="big-title">Hasil Ranking Vendor</div>', unsafe_allow_html=True)
st.caption("Step 2/6 — Ranking")
st.progress(30)

# =========================
# VALIDASI DATA
# =========================
if "vendors" not in st.session_state or len(st.session_state.vendors) == 0:
    st.error("Data vendor kosong.")
    st.stop()

if "weights" not in st.session_state:
    st.error("Bobot tidak ditemukan.")
    st.stop()

vendors = st.session_state.vendors
weights = st.session_state.weights

# =========================
# HITUNG COPRAS
# =========================
results = hitung_copras(vendors, weights)
st.session_state.results = results  # simpan untuk page lain

df = pd.DataFrame(results)
df["Rank"] = df.index + 1

# =========================
# TABEL
# =========================
st.subheader("Tabel Ranking")

st.dataframe(
    df[["Rank", "name", "basic_score", "complexity", "final_score"]],
    use_container_width=True
)

# =========================
# VENDOR TERBAIK
# =========================
best = df.iloc[0]
st.success(f"🏆 Vendor Terbaik: {best['name']} (Skor: {best['final_score']})")

# =========================
# GRAFIK
# =========================
st.subheader("Grafik Skor Akhir")

fig, ax = plt.subplots()
ax.bar(df["name"], df["final_score"])
ax.set_xlabel("Vendor")
ax.set_ylabel("Skor Akhir")
plt.xticks(rotation=45)

st.pyplot(fig)

# =========================
# NAVIGASI
# =========================
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    if st.button("⬅️ Kembali ke Input"):
        st.switch_page("pages/1_Input_Data.py")

with col2:
    if st.button("➡️ Lanjut ke Detail Proses"):
        st.session_state.step = 3
        st.switch_page("pages/3_Detail_Proses.py")
