num =  int(input("enter amrstrong number::"))

sum1=0
temp = num
temp1 = num
count = 0

while(temp>0):
    rem = temp%10
    count += 1
    temp=temp//10

while(num>0):
    rem = num%10
    sum1 =sum1 + (rem ** count)
    num=num//10


if(temp1==sum1):
    print("this is amrstrong num")
else:
    print("this not amrstrong num")