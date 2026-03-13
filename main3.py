fiyat= int(input("Son üç yılda gönderilen hediyelerin fiyatını giriniz :"))

if 5000<fiyat<25000:
    vergi = (100 +(fiyat-5000)*0.08)
    print(f"Amount of tax: {vergi} euros")

elif 25000<fiyat<55000:
    vergi = (1700 +(fiyat-25000)*0.1)
    print(f"Amount of tax: {vergi} euros")

elif 55000<fiyat<200000:
    vergi = (4700 +(fiyat-55000)*0.12)
    print(f"Amount of tax: {vergi} euros")

elif 200000<fiyat<1000000:
    vergi = (22100 +(fiyat-200000)*0.15)
    print(f"Amount of tax: {vergi} euros")

elif fiyat>1000000:
    vergi = (142100 +(fiyat-1000000)*0.17)
    print(f"Amount of tax: {vergi} euros")

else:
    print("no tax")