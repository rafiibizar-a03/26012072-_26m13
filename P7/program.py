
total = 0

while True:
    print("\n=== CUCI MOTOR ===")
    print("1. Cuci Biasa - Rp15.000")
    print("2. Cuci Salju - Rp20.000")
    print("3. Cuci Komplit - Rp30.000")
    print("0. Selesai")

    pilih = int(input("Pilih layanan: "))

    if pilih == 0:
        break
    elif pilih == 1:
        tarif = 15000
        nama = "Cuci Biasa"
    elif pilih == 2:
        tarif = 20000
        nama = "Cuci Salju"
    elif pilih == 3:
        tarif = 30000
        nama = "Cuci Komplit"
    else:
        print("Pilihan salah!")
        continue

    jumlah = int(input("Jumlah motor: "))
    biaya = tarif * jumlah
    total += biaya

    print("Layanan:", nama)
    print("Total biaya: Rp", biaya)

print("Total pendapatan: Rp", total)
print("Program selesai")
