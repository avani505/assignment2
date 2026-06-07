def fun(num1,num2,num3):
    if num1>num2 and num1>num3:
        print(f"{num1} is greater")
    elif num2>num1 and num2>num3:
        print(f"{num2} is greater")
    else:
        print(f"{num3} is greater")
fun(num1=(input("enter no1: ")),num2=(input("enter no2: ")),num3=(input("enter no3: ")))