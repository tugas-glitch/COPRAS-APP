import streamlit as st
import pandas as pd
import io

# ======================================================
# SIDEBAR
# ======================================================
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

# ======================================================
# HEADER
# ======================================================
st.title("Input Data Vendor")
st.caption("Step 1 / 7 — Input Data")
st.progress(10)

# ======================================================
# SESSION STATE INIT (ANTI BUG)
# ======================================================
if "vendors" not in st.session_state:
    st.session_state.vendors = []

if "weights" not in st.session_state:
    st.session_state.weights = {
        "biaya": 0.4,
        "kualitas": 0.3,
        "waktu": 0.2,
        "reputasi": 0.1
    }

if "excel_valid" not in st.session_state:
    st.session_state.excel_valid = False

if "data_ready" not in st.session_state:
    st.session_state.data_ready = False

# ======================================================
# AUTO NORMALISASI BOBOT
# ======================================================
def normalize_weights(weights: dict):
    total = sum(weights.values())
    if total <= 0:
        return weights, False
    return {k: v / total for k, v in weights.items()}, True

# ======================================================
# INPUT BOBOT
# ======================================================
st.header("Bobot Kriteria (Bebas, Auto Normalisasi)")

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.session_state.weights["biaya"] = st.number_input("Biaya", min_value=0.0, value=st.session_state.weights["biaya"])
with c2:
    st.session_state.weights["kualitas"] = st.number_input("Kualitas", min_value=0.0, value=st.session_state.weights["kualitas"])
with c3:
    st.session_state.weights["waktu"] = st.number_input("Waktu", min_value=0.0, value=st.session_state.weights["waktu"])
with c4:
    st.session_state.weights["reputasi"] = st.number_input("Reputasi", min_value=0.0, value=st.session_state.weights["reputasi"])

st.caption(f"Total bobot (sementara): **{round(sum(st.session_state.weights.values()), 3)}**")
st.info("Bobot akan dinormalisasi otomatis saat klik **Simpan Data**")

# ======================================================
# DOWNLOAD CONTOH EXCEL (FIX)
# ======================================================
st.header("📄 Contoh Format Excel")

template_df = pd.DataFrame({
    "Nama Vendor": ["Vendor A", "Vendor B"],
    "Biaya": [500, 450],
    "Kualitas": [80, 90],
    "Waktu": [30, 25],
    "Reputasi": [85, 90],
    "Kompleksitas": [1.0, 1.0]
})

buffer = io.BytesIO()
with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
    template_df.to_excel(writer, index=False, sheet_name="Data Vendor")

st.download_button(
    "⬇️ Download Contoh Excel",
    data=buffer.getvalue(),
    file_name="contoh_input_copras.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

# ======================================================
# IMPORT EXCEL (FORMAT BEBAS)
# ======================================================
st.header("Import Excel (Format Bebas)")

uploaded_file = st.file_uploader("Upload file Excel (.xlsx)", type=["xlsx"])

mapping = {
    "name": ["nama", "vendor", "name"],
    "biaya": ["biaya", "cost", "harga"],
    "kualitas": ["kualitas", "quality"],
    "waktu": ["waktu", "time"],
    "reputasi": ["reputasi", "reputation"],
    "complexity": ["kompleksitas", "complexity"]
}

def norm(x): return x.lower().replace(" ", "")

def find_col(cols, aliases):
    for c in cols:
        for a in aliases:
            if norm(a) in norm(c):
                return c
    return None

if uploaded_file:
    try:
        df = pd.read_excel(uploaded_file)
        st.dataframe(df, use_container_width=True)

        col_map = {}
        missing = False

        for k, aliases in mapping.items():
            found = find_col(df.columns, aliases)
            if not found:
                st.error(f"❌ Kolom '{k}' tidak ditemukan")
                missing = True
            col_map[k] = found

        if not missing:
            st.session_state.vendors = [
                {
                    "name": str(r[col_map["name"]]),
                    "biaya": float(r[col_map["biaya"]]),
                    "kualitas": float(r[col_map["kualitas"]]),
                    "waktu": float(r[col_map["waktu"]]),
                    "reputasi": float(r[col_map["reputasi"]]),
                    "complexity": float(r[col_map["complexity"]]),
                }
                for _, r in df.iterrows()
            ]
            st.session_state.excel_valid = True
            st.session_state.data_ready = False
            st.success("✅ Excel berhasil dibaca")

    except Exception as e:
        st.error(f"Gagal membaca Excel: {e}")

# ======================================================
# INPUT MANUAL
# ======================================================
st.header("Input Manual")

jumlah = st.number_input("Jumlah Vendor", min_value=1, value=max(1, len(st.session_state.vendors)))

manual_vendors = []
manual_valid = True

for i in range(int(jumlah)):
    st.subheader(f"Vendor {i+1}")
    a, b, c = st.columns(3)

    with a:
        name = st.text_input("Nama Vendor", key=f"name_{i}")
        biaya = st.number_input("Biaya", min_value=0.0, key=f"biaya_{i}")
    with b:
        kualitas = st.number_input("Kualitas", min_value=0.0, key=f"kualitas_{i}")
        waktu = st.number_input("Waktu", min_value=0.0, key=f"waktu_{i}")
    with c:
        reputasi = st.number_input("Reputasi", min_value=0.0, key=f"reputasi_{i}")
        complexity = st.number_input("Kompleksitas", min_value=0.0, value=1.0, key=f"complexity_{i}")

    if name.strip() == "":
        manual_valid = False

    manual_vendors.append({
        "name": name,
        "biaya": biaya,
        "kualitas": kualitas,
        "waktu": waktu,
        "reputasi": reputasi,
        "complexity": complexity
    })

# ======================================================
# SIMPAN DATA (SATU-SATUNYA VALIDATOR)
# ======================================================
st.header("Simpan & Kunci Data")

source = st.radio("Sumber Data", ["Excel", "Manual"])

if st.button("💾 Simpan Data"):
    st.session_state.weights, ok = normalize_weights(st.session_state.weights)

    if not ok:
        st.error("Bobot tidak valid")
        st.stop()

    if source == "Excel":
        if not st.session_state.excel_valid:
            st.error("Data Excel belum valid")
        else:
            st.session_state.data_ready = True
            st.success("✅ Data Excel SIAP")

    else:
        if not manual_valid:
            st.error("Data manual belum valid")
        else:
            st.session_state.vendors = manual_vendors
            st.session_state.data_ready = True
            st.success("✅ Data Manual SIAP")

# ======================================================
# PREVIEW & EDIT
# ======================================================
st.header("Preview & Edit Data")

if st.session_state.vendors:
    df_edit = pd.DataFrame(st.session_state.vendors)
    edited = st.data_editor(df_edit, num_rows="dynamic", use_container_width=True)
    st.session_state.vendors = edited.to_dict(orient="records")

# ======================================================
# NEXT STEP
# ======================================================
st.markdown("---")

if st.button("➡️ Lanjut ke Ranking", disabled=not st.session_state.data_ready):
    st.session_state.step = 2
    st.switch_page("pages/2_Hasil_Ranking.py")
