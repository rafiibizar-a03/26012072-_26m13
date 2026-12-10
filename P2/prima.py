
n = int(input("Cari bilangan prima sampai: "))

jumlah = 0

for angka in range(2, n + 1):
    prima = True

    for i in range(2, angka):
        if angka % i == 0:
            prima = False
            break

    if prima:
        print(angka, end=" ")
        jumlah += 1

print()
print("Ada", jumlah, "bilangan prima")
