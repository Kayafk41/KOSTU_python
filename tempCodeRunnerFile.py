giris=int(input("sayigir:")).split()
sayilar=[]
for i in giris:
    sayilar.append(int(i))
print("top:", sum(sayilar))
print(max(sayilar))