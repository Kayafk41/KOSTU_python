duraklar=[("lale",3),("çınar",7),("liman",5)]
toplam=0
for ad,dakika in duraklar:
    print(f"{ad}:{dakika} dk")
    toplam +=dakika
print("toplam:", toplam , "dk")
