gunsaat =int(input("Çalışma saatini giriniz :"))
gunucret =float(input("Saatlik ücreti giriniz :"))
gun= input("çalıştığınız günü giriniz :").upper
ucret=0

if gun=="PAZAR":
    maas=gunucret*gunsaat*2
    print(f"Günlük maaşınız = {maas}")

else:
    maas=gunucret*gunsaat
    print(f"Günlük maaşınız = {maas}")


