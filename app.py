import streamlit as st

st.set_page_config(
    page_title="Simulasi Antrean Loket",
    page_icon="🎫"
)

st.title("🎫 Simulasi Antrean Loket")
st.subheader("Sistem Antrean FIFO")
st.write("FIFO (First In First Out) berarti pelanggan yang datang lebih dahulu akan dilayani lebih dahulu.")

# Menyiapkan data antrean
if "antrean" not in st.session_state:
    st.session_state.antrean = []

if "nomor" not in st.session_state:
    st.session_state.nomor = 0

if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

st.divider()

# Menambahkan pelanggan
st.header("1. Ambil Nomor Antrean")

nama = st.text_input("Masukkan nama pelanggan")

if st.button("Ambil Nomor Antrean"):
    if nama.strip():
        st.session_state.nomor += 1
        data = {
            "nomor": st.session_state.nomor,
            "nama": nama.strip()
        }   
        st.session_state.antrean.append(data)
        st.success(
            f"Nomor antrean A{st.session_state.nomor:03d} berhasil diambil!"
        )
    else:
        st.warning("Silakan masukkan nama pelanggan terlebih dahulu.")

st.divider()

# Menampilkan antrean
st.header("2. Daftar Antrean")

st.metric("Jumlah Pelanggan Menunggu", len(st.session_state.antrean))

if st.session_state.antrean:
    for pelanggan in st.session_state.antrean:
        st.write(
            f"🎫 A{pelanggan['nomor']:03d} - {pelanggan['nama']}"
        )
else:
    st.info("Belum ada pelanggan dalam antrean.")

st.divider()

# Melayani pelanggan
st.header("3. Pelayanan Loket")

if st.button("Panggil Antrean Berikutnya"):
    if st.session_state.antrean:
        pelanggan = st.session_state.antrean.pop(0)
        st.session_state.riwayat.append(pelanggan)
        st.success(
            f"Pelanggan {pelanggan['nama']} "
            f"dengan nomor A{pelanggan['nomor']:03d} sedang dilayani."
        )
    else:
        st.warning("Tidak ada pelanggan yang menunggu.")

st.divider()

# Riwayat pelayanan
st.header("4. Riwayat Pelayanan")

if st.session_state.riwayat:
    for pelanggan in st.session_state.riwayat:
        st.write(
            f"✅ A{pelanggan['nomor']:03d} - {pelanggan['nama']}"
        )
else:
    st.info("Belum ada pelanggan yang dilayani.")

st.divider()

# Reset antrean
if st.button("Reset Semua Data"):
    st.session_state.antrean = []
    st.session_state.riwayat = []
    st.session_state.nomor = 0
    st.rerun()

st.caption("Tugas PTI 12 - Nomor Urut 43")
