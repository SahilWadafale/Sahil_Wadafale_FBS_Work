num =  int(input("enter strong number::"))

sum1=0
temp = num

while(num>0):
    rem = num%10
    num=num//10
    fact =1
    for i in range(1,rem+1):
        fact  *= i
    sum1 +=fact


if(temp==sum1):
    print("this is strong num")
else:
    print("this not strong num")