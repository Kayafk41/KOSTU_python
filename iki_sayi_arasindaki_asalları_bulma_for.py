sayi1 = int(input("küçük sayıyı giriniz:"))
sayi2 = int(input("büyük sayıyı giriniz:"))

for i in range(sayi1, sayi2 + 1):
    if i > 1:
        asal = True
        for j in range(2, i):
            if i % j == 0:
                asal = False
                break
        
        if asal:
            print(i, end=" ")