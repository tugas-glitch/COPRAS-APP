import streamlit as st

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(
    page_title="SPK COPRAS",
    page_icon="📊",
    layout="centered"
)

# ======================================================
# SIDEBAR (GLOBAL NAVIGATION)
# ======================================================
with st.sidebar:
    st.title("📊 SPK COPRAS")

    st.markdown("### Menu Utama")
    st.page_link("app.py", label="🏠 Home")
    st.page_link("pages/1_Input_Data.py", label="▶️ Mulai Perhitungan")

    st.markdown("---")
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

# ======================================================
# HERO SECTION
# ======================================================
st.markdown(
    """
    <h1 style="text-align:center;">📊 Sistem Pendukung Keputusan</h1>
    <h2 style="text-align:center;">Metode COPRAS</h2>
    <p style="text-align:center; font-size:18px;">
        Aplikasi untuk membantu pemilihan vendor terbaik secara <b>objektif</b>,
        <b>transparan</b>, dan <b>sistematis</b>.
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# ======================================================
# FEATURE HIGHLIGHT
# ======================================================
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("### ⚖️ Multi-Kriteria")
    st.write("Menilai alternatif berdasarkan biaya, kualitas, waktu, dan reputasi.")

with c2:
    st.markdown("### 📈 Metode COPRAS")
    st.write("Metode ilmiah yang banyak digunakan dalam penelitian akademik.")

with c3:
    st.markdown("### 📄 Laporan Otomatis")
    st.write("Hasil dapat diekspor ke Excel, CSV, dan PDF.")

st.markdown("---")

# ======================================================
# CTA BUTTON
# ======================================================
st.markdown("## 🚀 Mulai Sekarang")

c1, c2 = st.columns(2)

with c1:
    if st.button("▶️ Mulai Perhitungan", use_container_width=True):
        st.switch_page("pages/1_Input_Data.py")

with c2:
    if st.button("ℹ️ Tentang Metode COPRAS", use_container_width=True):
        st.switch_page("pages/4_Tentang_COPRAS.py")

# ======================================================
# FOOTER
# ======================================================
st.markdown("---")
st.caption(
    "Aplikasi ini dikembangkan sebagai bagian dari Sistem Pendukung Keputusan (SPK) "
    "untuk pemilihan vendor menggunakan metode COPRAS."
)
