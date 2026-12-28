pazartesi=[4,7,4,2,5,7,4]
salı=[7,1,2,6,1]
pzt=set(pazartesi)
sal=set(salı)
print("pazartesi kayıt sayısı:",len(pazartesi))
print("pazartesi gelen kişi:" , len(pzt))
print("2gün gelen :", pzt &sal)
print("yanlız salı gelen:", sal-pzt)
print("toplam farklı kişi :", len(pzt|sal))
