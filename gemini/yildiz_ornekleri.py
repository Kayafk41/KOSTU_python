# Python Yıldız Basma Örnekleri

satir = 5

print("1. Kare")
for i in range(satir):
    print("* " * satir)

print("\n2. Dik Üçgen")
for i in range(1, satir + 1):
    print("* " * i)

print("\n3. Ters Dik Üçgen")
for i in range(satir, 0, -1):
    print("* " * i)

print("\n4. Sağa Dayalı Dik Üçgen")
for i in range(1, satir + 1):
    print(" " * (satir - i) + "*" * i)

print("\n5. Piramit")
for i in range(1, satir + 1):
    print(" " * (satir - i) + "* " * i)

print("\n6. Ters Piramit")
for i in range(satir, 0, -1):
    print(" " * (satir - i) + "* " * i)

print("\n7. Baklava Dilimi (Elmas)")
for i in range(1, satir + 1):
    print(" " * (satir - i) + "* " * i)
for i in range(satir - 1, 0, -1):
    print(" " * (satir - i) + "* " * i)

print("\n8. İçi Boş Kare")
for i in range(satir):
    if i == 0 or i == satir - 1:
        print("* " * satir)
    else:
        print("* " + "  " * (satir - 2) + "*")
