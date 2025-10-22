n = int(input("Masukkan angka maksimum: "))

for i in range(1, n + 1):
    if i % 2 == 0:
        print(f"{i} adalah bilangan genap")
    else:
        print(f"{i} adalah bilangan ganjil")