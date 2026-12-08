kelime = input("Bir kelime giriniz: ")

for i in range(1, len(kelime) + 1):
    print(kelime[:i], end="")
    print()