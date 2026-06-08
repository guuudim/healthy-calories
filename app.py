import streamlit as st
import pandas as pd

# Konfigurasi halaman
st.set_page_config(
    page_title="Healthy Calories",
    page_icon="🥗",
    layout="wide"
)

st.title("🥗 Healthy Calories")
st.subheader("Aplikasi Pemantauan Kalori dan Nutrisi Harian")

# Inisialisasi data
if "makanan" not in st.session_state:
    st.session_state.makanan = []

# Sidebar
st.sidebar.header("Target Harian")
target_kalori = st.sidebar.number_input(
    "Target Kalori (kkal)",
    min_value=1000,
    max_value=5000,
    value=2000
)

# Form input
st.header("➕ Tambah Konsumsi Makanan / Minuman")

with st.form("form_makanan"):
    nama = st.text_input("Nama Makanan / Minuman")

    col1, col2 = st.columns(2)

    with col1:
        kalori = st.number_input("Kalori (kkal)", min_value=0)

    with col2:
        protein = st.number_input("Protein (gram)", min_value=0)

    karbo = st.number_input("Karbohidrat (gram)", min_value=0)
    lemak = st.number_input("Lemak (gram)", min_value=0)

    submit = st.form_submit_button("Tambah Data")

    if submit and nama:
        st.session_state.makanan.append({
            "Nama": nama,
            "Kalori": kalori,
            "Protein": protein,
            "Karbohidrat": karbo,
            "Lemak": lemak
        })
        st.success(f"{nama} berhasil ditambahkan!")

# Dataframe
st.header("📋 Laporan Harian")

if st.session_state.makanan:

    df = pd.DataFrame(st.session_state.makanan)

    st.dataframe(df, use_container_width=True)

    total_kalori = df["Kalori"].sum()
    total_protein = df["Protein"].sum()
    total_karbo = df["Karbohidrat"].sum()
    total_lemak = df["Lemak"].sum()

    st.header("📊 Statistik Nutrisi")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Kalori", f"{total_kalori} kkal")
    c2.metric("Protein", f"{total_protein} g")
    c3.metric("Karbo", f"{total_karbo} g")
    c4.metric("Lemak", f"{total_lemak} g")

    persen = min(total_kalori / target_kalori, 1.0)

    st.subheader("Progress Target Kalori")
    st.progress(persen)

    st.write(
        f"**{total_kalori} / {target_kalori} kkal** "
        f"({persen*100:.1f}%)"
    )

    st.subheader("Grafik Kalori")

    grafik = df[["Nama", "Kalori"]].set_index("Nama")
    st.bar_chart(grafik)

else:
    st.info("Belum ada data makanan yang ditambahkan.")

# Jadwal makan
st.header("⏰ Jadwal Makan Harian")

jadwal = pd.DataFrame({
    "Waktu": [
        "07:00",
        "10:00",
        "13:00",
        "16:00",
        "19:00"
    ],
    "Kegiatan": [
        "Sarapan",
        "Snack Pagi",
        "Makan Siang",
        "Snack Sore",
        "Makan Malam"
    ]
})

st.table(jadwal)

# Footer
st.markdown("---")
st.caption("Healthy Calories © 2026")