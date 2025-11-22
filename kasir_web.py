import streamlit as st
import pandas as pd

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Mesin Kasir Python", page_icon="🛒")

# --- DATA BARANG ---
daftar_produk = {
    "1": {"nama": "Nasi Goreng", "harga": 15000},
    "2": {"nama": "Ayam Bakar", "harga": 20000},
    "3": {"nama": "Es Teh Manis", "harga": 5000},
    "4": {"nama": "Jus Jeruk", "harga": 8000},
    "5": {"nama": "Kopi Hitam", "harga": 6000}
}

# --- FUNGSI PEMBANTU ---
def format_rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")

# --- INISIALISASI SESSION STATE (Memori Sementara) ---
if 'keranjang' not in st.session_state:
    st.session_state.keranjang = []

# --- TAMPILAN UTAMA (SIDEBAR) ---
st.sidebar.header("🛒 Menu Kasir")
st.sidebar.markdown("Pilih barang yang ingin dibeli:")

# Membuat list pilihan untuk dropdown
opsi_menu = [f"{k} - {v['nama']} ({format_rupiah(v['harga'])})" for k, v in daftar_produk.items()]
pilihan = st.sidebar.selectbox("Pilih Menu:", opsi_menu)

# Ambil kode dari pilihan (karakter pertama)
kode_pilihan = pilihan.split(" - ")[0]
harga_pilihan = daftar_produk[kode_pilihan]['harga']
nama_pilihan = daftar_produk[kode_pilihan]['nama']

jumlah = st.sidebar.number_input("Jumlah Beli:", min_value=1, value=1, step=1)

if st.sidebar.button("Tambah ke Keranjang"):
    subtotal = harga_pilihan * jumlah
    
    # Masukkan ke session state
    st.session_state.keranjang.append({
        "Nama Barang": nama_pilihan,
        "Harga Satuan": format_rupiah(harga_pilihan),
        "Qty": jumlah,
        "Subtotal": subtotal # Disimpan angka asli untuk hitungan
    })
    st.success(f"Berhasil menambahkan {nama_pilihan} (x{jumlah})")

# Tombol Reset
if st.sidebar.button("Hapus Keranjang / Transaksi Baru"):
    st.session_state.keranjang = []
    st.rerun()

# --- TAMPILAN UTAMA (KANAN) ---
st.title("🍽️ Resto Python - Kasir Digital")
st.markdown("---")

# Tampilkan Tabel Keranjang
if len(st.session_state.keranjang) > 0:
    st.subheader("📋 Daftar Pesanan")
    
    # Persiapkan data untuk tabel
    data_tabel = []
    total_belanja = 0
    
    for item in st.session_state.keranjang:
        total_belanja += item['Subtotal']
        data_tabel.append({
            "Nama Barang": item['Nama Barang'],
            "Harga Satuan": item['Harga Satuan'],
            "Qty": item['Qty'],
            "Subtotal": format_rupiah(item['Subtotal'])
        })
    
    # Tampilkan tabel menggunakan Pandas agar rapi
    df = pd.DataFrame(data_tabel)
    st.table(df)
    
    st.markdown(f"### Total Tagihan: **{format_rupiah(total_belanja)}**")
    
    st.markdown("---")
    st.subheader("💳 Pembayaran")
    
    # Input Pembayaran
    uang_bayar = st.number_input("Masukkan Uang Tunai (Rp):", min_value=0, step=1000)
    
    if st.button("Bayar Sekarang"):
        if uang_bayar < total_belanja:
            kurang = total_belanja - uang_bayar
            st.error(f"Uang tidak cukup! Kurang {format_rupiah(kurang)}")
        else:
            kembalian = uang_bayar - total_belanja
            st.balloons() # Efek visual balon
            st.success("✅ Pembayaran Berhasil!")
            
            # Tampilkan Struk Digital
            st.info(f"""
            **STRUK PEMBELIAN**
            
            Total Belanja : {format_rupiah(total_belanja)}
            Tunai         : {format_rupiah(uang_bayar)}
            Kembali       : {format_rupiah(kembalian)}
            
            *Terima kasih telah berbelanja!*
            """)
            
else:
    st.info("Keranjang belanja masih kosong. Silakan pilih menu di sebelah kiri.")