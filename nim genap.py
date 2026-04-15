def fibonacci(n):
    a, b = 1, 1
    hasil = []
    for i in range(n):
        hasil.append(a)
        a, b = b, a + b
    return hasil

while True:
    print("\nMenu Pilihan")
    print("1. Barisan Fibonacci")
    print("2. M Kali N")
    print("0. Keluar")

    pilihan = input("Pilih Menu: ")

    if pilihan == "1":
        jumlah = int(input("Masukkan Jumlah Suku: "))
        fib = fibonacci(jumlah)
        print("Barisan fibonacci sebanyak", jumlah, "suku:")
        print(", ".join(map(str, fib)))

    elif pilihan == "2":
        bilangan = int(input("Masukkan Suatu Bilangan Bulat: "))
        pengali = int(input("Masukkan Suatu Bilangan Pengali: "))
        hasil = bilangan * pengali
        print(f"{bilangan} x {pengali} = {hasil}")

    elif pilihan == "0":
        print("Keluar program.")
        break

    else:
        print("Pilihan tidak valid!")