number1 =int(input("Number1 :"))
number2 =int(input("Number2 :"))
operation = input("operation :")

if operation == "add":
    print(f"Sonuç ={number1}+{number2} = {number1+number2}")

elif operation =="multiply":
    print(f"Sonuç ={number1}*{number2} ={number1*number2}")

elif operation =="subtract":
    print(f"Sonuç ={number1}-{number2} ={number1-number2}")

elif operation =="divide":
    if number2!=0:
        print(f"Sonuç ={number1}/{number2} ={number1/number2}")

else:
    print("Yanlış veri girdiniz")
    

