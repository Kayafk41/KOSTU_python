big=[]
ogrenciler = [("Zeynep", 82), ("Mert", 45), ("Ece", 91), ("Kaan", 68)]
for i in range(len(ogrenciler)):
    if ogrenciler[i][1]>=50:
        big.append(ogrenciler[i][0].upper())
print(big)
sirali=sorted(big , key=lambda x: x[1] , reverse=True)

