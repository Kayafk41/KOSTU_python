eb=0
ort=0
while True:
    sayi=int(input(":"))
    
    if sayi<0:
        print("negatif sayılar işleme alınmaz:")
        continue
    elif sayi>0:
        if sayi > eb:
            ort = eb
            eb = sayi
        elif sayi > ort and sayi != eb:
            ort = sayi
    else:
        print(eb,ort)
        break