teker="kırk kırık kiremit kırıldı"
adet=0
harf=0
while harf<len(teker):
    if teker[harf]== "k":
        adet+=1
    harf+=1
print(adet)