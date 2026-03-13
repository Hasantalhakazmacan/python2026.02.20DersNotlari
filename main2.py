yil = int(input("Please type in a year: "))

if yil%4==0:
    if yil%100!=0:
        print(f"That {yil} is a leap year")
    elif yil%400==0:
        print(f"That {yil} is a leap year")
    else:
        print(f"That {yil} is a not leap year.")

else:
    print(f"That {yil} is a not leap year.")