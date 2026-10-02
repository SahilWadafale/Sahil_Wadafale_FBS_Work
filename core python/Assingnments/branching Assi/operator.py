# /take a two num , operator and perform operations

print("*,/,+,-,%,//,**")
num1 = int(input("Enter First Num1: "))
num2 = int(input("Enter First Num2: "))

opt = input("Enter operator:")

if (opt == '+'):
    res=num1 + num2
    print(res)
elif(opt == '-'):
    res=num1 - num2
    print(res)
elif(opt == '*'):
    res=num1 * num2
    print(res)
elif(opt == '/'):
    res=num1 / num2
    print(res)
elif(opt == '//'):
    res=num1 // num2
    print(res)
elif(opt == '%'):
    res=num1 % num2
    print(res)
else:
    res=num1 ** num2
    print(res)