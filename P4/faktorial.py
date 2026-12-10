n = int(input("Masukkan angka: "))

if n < 0:
    print("Faktorial bilangan negatif tidak ada")
else:
    faktorial = 1
    proses = ""

    for i in range(n, 0, -1):
        faktorial *= i
        proses += str(i)

        if i > 1:
            proses += " x "

    print(f"{n}! = {proses} = {faktorial}")