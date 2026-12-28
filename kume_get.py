il= {"06":"ankara","35":"izmir" , "25":"ERZURUM"}
print(il.get("35"))
print(il.get("99"))
print(il.get("99","bilinmiyor"))
kod= input("plaka kodu:")
print(il.get(kod,"listedeyok"))