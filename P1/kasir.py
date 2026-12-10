total = 0
jumlah = 0

while True:
    harga = int(input("Harga barang (0 untuk selesai): "))

    if harga == 0:
        break

    total += harga
    jumlah += 1

print("Jumlah barang :", jumlah)
print("Total belanja : Rp" + format(total, ",").replace(",", "."))