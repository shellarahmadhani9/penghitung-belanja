# ==========================================
# PROGRAM PENGHITUNG BELANJA
# ==========================================

print("=== PROGRAM PENGHITUNG BELANJA ===")

# Meminta input jumlah barang dari pengguna
jumlah_barang = int(input("Masukkan jumlah barang: "))

# Inisialisasi variabel untuk menampung akumulasi total harga belanjaan
total_belanja = 

# =========================================================================
# BAGIAN PENTING 1: Perulangan (for/range) & Aritmatika Penjumlahan
# =========================================================================
for i in range(jumlah_barang):
    harga_barang = float(input(f"Harga barang ke-{i + 1}: "))
    total_belanja += harga_barang  # Fungsi aritmatika penjumlahan

# Menampilkan total belanja sebelum diskon
print(f"\nTotal belanja : Rp{int(total_belanja)}")


# =========================================================================
# BAGIAN PENTING 2: Percabangan (if-elif-else) Aturan Diskon
# =========================================================================
if total_belanja >= 500000:
    persen_diskon = 0.10  # Diskon 10% untuk belanja >= 500rb
elif total_belanja >= 250000:
    persen_diskon = 0.05  # Diskon 5% untuk belanja >= 250rb dan < 500rb
else:
    persen_diskon = 0.0   # Tidak ada diskon di bawah 250rb

# Menghitung nominal diskon dan total akhir yang harus dibayar
jumlah_diskon = total_belanja * persen_diskon
total_bayar = total_belanja - jumlah_diskon

# Menampilkan hasil akhir diskon dan total bayar
print(f"Diskon        : Rp{int(jumlah_diskon)}")
print(f"Total bayar   : Rp{int(total_bayar)}")   