sayi=int(input())
asal=False
if sayi<2:
    asal=False
else:
    for i in range(2,sayi):
        if sayi%i ==0:
            print("asal değil")
            break
        else:
            print("asaldır")
            break