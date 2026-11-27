sayi=int(input("mükkemmel olduğunu düşnüdğünüz pozitif sayıyı giriniz:"))
x=0
for i in range(1,(sayi//2)+1,1):
    if sayi%i==0:
        x=x+i
if sayi==x:
    print("mükko")
else:
    print("yukyuuk")