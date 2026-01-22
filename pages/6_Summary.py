import streamlit as st
import pandas as pd

# ======================================================
# GUARD MINIMAL (HANYA CEK DATA ADA)
# ======================================================
if "vendors" not in st.session_state or len(st.session_state.vendors) == 0:
    st.warning("⚠ Data belum tersedia. Silakan mulai dari Input Data.")
    st.stop()

# ======================================================
# HEADER
# ======================================================
st.title("Summary Hasil COPRAS")
st.caption("Step 5/6 — Ringkasan Akhir")
st.progress(80)

# ======================================================
# DATA
# ======================================================
vendors = st.session_state.vendors
weights = st.session_state.get("weights", {
    "biaya": 0.4,
    "kualitas": 0.3,
    "waktu": 0.2,
    "reputasi": 0.1
})

# ======================================================
# HITUNG COPRAS FINAL (PAKAI BOBOT FINAL)
# ======================================================
results = []
for v in vendors:
    score = (
        v["biaya"] * weights["biaya"]
        + v["kualitas"] * weights["kualitas"]
        + v["waktu"] * weights["waktu"]
        + v["reputasi"] * weights["reputasi"]
    ) * v.get("complexity", 1.0)

    results.append({
        "Vendor": v["name"],
        "Skor Akhir": round(score, 4)
    })

df = pd.DataFrame(results).sort_values("Skor Akhir", ascending=False).reset_index(drop=True)

# ======================================================
# TAMPILAN RINGKAS
# ======================================================
st.subheader("🏆 Ranking Akhir Vendor")
st.dataframe(df, use_container_width=True)

if len(df) > 0:
    st.success(f"🎯 Vendor terbaik: **{df.iloc[0]['Vendor']}**")

# ======================================================
# INFO BOBOT FINAL
# ======================================================
st.markdown("### ⚖️ Bobot Kriteria (Final)")
wb = pd.DataFrame(
    list(weights.items()),
    columns=["Kriteria", "Bobot"]
)
st.table(wb)

st.info(
    "ℹ Bobot di atas adalah bobot final (hasil normalisasi otomatis pada Input Data). "
    "Halaman Summary bersifat **read-only** dan tidak melakukan validasi ulang."
)

# ======================================================
# NAVIGASI (TIDAK DIKUNCI)
# ======================================================
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    if st.button("⬅️ Kembali ke Sensitivity"):
        st.switch_page("pages/5_Sensitivity_Analysis.py")

with col2:
    if st.button("➡️ Lanjut ke Export"):
        st.switch_page("pages/7_Export.py")
