#kasir.py
# tugas 1: kasir dengan diskon yang diketik pengguna dalam persen

# Input
nama_barang = input("Nama barang: ")
harga_satuan = int(input("Harga satuan: "))
jumlah_beli = int(input("Jumlah beli: "))
persen_diskon = float(input("Diskon (%): "))

# Proses
total = harga_satuan * jumlah_beli
diskon = total * persen_diskon / 100
bayar = total - diskon

# Output
print(f"{nama_barang} x{jumlah_beli}")
print(f"Total  : Rp{total:,.0f}")
print(f"Diskon : Rp{diskon:,.0f}")
print(f"Bayar  : Rp{bayar:,.0f}")
