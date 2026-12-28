tarif={"hazırlık":15, "pişirme":40 , "dinlenme":10}
for adim,dk in tarif.items():
    print(f"{adim}: {dk} dk")
print(list(tarif.keys()))
print("toplam:", sum(tarif.values()),"dk")
