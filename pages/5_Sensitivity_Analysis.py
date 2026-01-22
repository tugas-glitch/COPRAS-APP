import streamlit as st
import pandas as pd

# ======================================================
# GUARD
# ======================================================
if "vendors" not in st.session_state or len(st.session_state.vendors) == 0:
    st.warning("⚠ Data belum tersedia. Kembali ke Input Data.")
    st.stop()

# ======================================================
# HEADER
# ======================================================
st.title("Sensitivity Analysis")
st.caption("Step 4/6 — Analisis Sensitivitas")
st.progress(60)

# ======================================================
# DATA
# ======================================================
vendors = st.session_state.vendors

# ======================================================
# AUTO NORMALISASI
# ======================================================
def normalize_weights(w):
    total = sum(w.values())
    if total <= 0:
        return w
    return {k: v / total for k, v in w.items()}

# ======================================================
# SLIDER BOBOT (BEBAS)
# ======================================================
st.header("Atur Bobot (Auto Normalisasi)")

c1, c2, c3, c4 = st.columns(4)

with c1:
    w_biaya = st.slider("Biaya", 0.0, 1.0, 0.3, 0.01)
with c2:
    w_kualitas = st.slider("Kualitas", 0.0, 1.0, 0.4, 0.01)
with c3:
    w_waktu = st.slider("Waktu", 0.0, 1.0, 0.2, 0.01)
with c4:
    w_reputasi = st.slider("Reputasi", 0.0, 1.0, 0.1, 0.01)

raw_weights = {
    "biaya": w_biaya,
    "kualitas": w_kualitas,
    "waktu": w_waktu,
    "reputasi": w_reputasi
}

normalized_weights = normalize_weights(raw_weights)

st.info(
    f"Bobot dinormalisasi otomatis → "
    f"Biaya={normalized_weights['biaya']:.2f}, "
    f"Kualitas={normalized_weights['kualitas']:.2f}, "
    f"Waktu={normalized_weights['waktu']:.2f}, "
    f"Reputasi={normalized_weights['reputasi']:.2f}"
)

# ======================================================
# HITUNG COPRAS (SIMPLIFIED)
# ======================================================
results = []

for v in vendors:
    score = (
        v["biaya"] * normalized_weights["biaya"]
        + v["kualitas"] * normalized_weights["kualitas"]
        + v["waktu"] * normalized_weights["waktu"]
        + v["reputasi"] * normalized_weights["reputasi"]
    ) * v["complexity"]

    results.append({
        "Vendor": v["name"],
        "Skor": round(score, 4)
    })

df = pd.DataFrame(results).sort_values("Skor", ascending=False).reset_index(drop=True)

st.subheader("Hasil Ranking (Sensitivity)")
st.dataframe(df, use_container_width=True)

# ======================================================
# NAVIGATION (TIDAK DIKUNCI)
# ======================================================
st.markdown("---")

c1, c2 = st.columns(2)

with c1:
    if st.button("⬅️ Kembali ke Detail"):
        st.switch_page("pages/3_Detail_Proses.py")

with c2:
    if st.button("➡️ Lanjut ke Summary"):
        st.switch_page("pages/6_Summary.py")
