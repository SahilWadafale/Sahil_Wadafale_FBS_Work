# addition of three digit 

num=int(input("Enter Three digit number:"))

d1=num%10
num=num//10

d2=num%10
num=num//10

d3=num%10
num=num//10

add = d1+d2+d3

print(add)

