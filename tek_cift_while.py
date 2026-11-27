sayi=int(input("pozitif bir sayı giriniz:"))
i=10
çift=0
tek=0
while sayi>0:
    if sayi%2==0 :
        çift=(sayi%i)+çift
        sayi= sayi//i
    else:
        tek=(sayi%i)+tek
        sayi= sayi//i
    
print("sayının tek basamakları toplamı:\t",tek)
print("sayının çift basamakları toplamı:\t",çift)

