sifre = 1234
deneme=5

while deneme>0:
    sifredeneme = int(input("lütfen şifrenizi giriniz"))
    if sifre==sifredeneme:
        print("giriş başarılı")
        break
    else:
        print("Şifre yanlış")
        deneme -=1
        
    if deneme==0:
        print("deneme hakkınız bitti")

