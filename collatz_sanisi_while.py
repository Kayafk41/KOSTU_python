sayi=int(input("bir sayı giriniz:"))

while sayi!=1:
    if sayi%2==0:
        print(sayi, end=" => ")
        sayi=sayi//2 
    else:
        print(sayi, end=" => ")
        sayi= (sayi*3)+1
print(sayi)