import streamlit as st
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
import io
from datetime import datetime

# ======================================================
# GUARD (DATA HARUS ADA, TIDAK TERKUNCI STEP)
# ======================================================
if "vendors" not in st.session_state or len(st.session_state.vendors) == 0:
    st.warning("⚠ Data belum tersedia. Silakan input data terlebih dahulu.")
    st.stop()

# ======================================================
# HEADER
# ======================================================
st.title("📤 Export Laporan COPRAS")
st.caption("Step 6/6 — Export PDF")
st.progress(100)

vendors = st.session_state.vendors
weights = st.session_state.weights

# ======================================================
# HITUNG COPRAS FINAL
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

df_result = pd.DataFrame(results).sort_values("Skor Akhir", ascending=False)

best_vendor = df_result.iloc[0]["Vendor"]

# ======================================================
# PREVIEW
# ======================================================
st.subheader("📊 Preview Ranking")
st.dataframe(df_result, use_container_width=True)

st.success(f"🏆 Vendor Terbaik: **{best_vendor}**")

# ======================================================
# GENERATE PDF
# ======================================================
def generate_pdf():
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # ---- Judul
    elements.append(Paragraph("<b>LAPORAN SISTEM PENDUKUNG KEPUTUSAN</b>", styles["Title"]))
    elements.append(Paragraph("<b>Metode COPRAS</b>", styles["Title"]))
    elements.append(Spacer(1, 12))

    # ---- Info umum
    elements.append(Paragraph(
        f"Tanggal: {datetime.now().strftime('%d %B %Y')}",
        styles["Normal"]
    ))
    elements.append(Spacer(1, 12))

    # ---- Deskripsi
    elements.append(Paragraph(
        "COPRAS (Complex Proportional Assessment) adalah metode pengambilan keputusan "
        "multikriteria untuk menentukan alternatif terbaik berdasarkan bobot kriteria.",
        styles["Normal"]
    ))
    elements.append(Spacer(1, 12))

    # ---- Bobot
    elements.append(Paragraph("<b>Bobot Kriteria</b>", styles["Heading2"]))
    weight_table = [["Kriteria", "Bobot"]]
    for k, v in weights.items():
        weight_table.append([k.capitalize(), round(v, 4)])

    elements.append(Table(weight_table, style=[
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey)
    ]))
    elements.append(Spacer(1, 12))

    # ---- Ranking
    elements.append(Paragraph("<b>Hasil Ranking Vendor</b>", styles["Heading2"]))
    rank_table = [["Peringkat", "Vendor", "Skor Akhir"]]
    for i, r in enumerate(df_result.itertuples(), start=1):
        rank_table.append([i, r.Vendor, r._2])

    elements.append(Table(rank_table, style=[
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey)
    ]))
    elements.append(Spacer(1, 12))

    # ---- Kesimpulan
    elements.append(Paragraph("<b>Kesimpulan</b>", styles["Heading2"]))
    elements.append(Paragraph(
        f"Berdasarkan perhitungan metode COPRAS, vendor terbaik adalah "
        f"<b>{best_vendor}</b> dengan skor tertinggi.",
        styles["Normal"]
    ))

    doc.build(elements)
    buffer.seek(0)
    return buffer

# ======================================================
# DOWNLOAD BUTTON
# ======================================================
pdf_buffer = generate_pdf()

st.download_button(
    label="⬇️ Download PDF Laporan COPRAS",
    data=pdf_buffer,
    file_name="Laporan_COPRAS.pdf",
    mime="application/pdf"
)

# ======================================================
# RESET BUTTON
# ======================================================
st.markdown("---")

if st.button("🔄 Reset Proses"):
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    st.switch_page("app.py")
