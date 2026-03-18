import random
kullan = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
uzunluk = int(input("şifrede kaç harf olsun?(Sayı yaz)"))
parola = ""
for i in range(uzunluk):
    harf = random.choice(kullan)
    parola += harf
print(parola)
