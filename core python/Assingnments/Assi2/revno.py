# reverse number

num = 432
rev=0
d1=num%10
rev = rev * 10+d1
num=num//10

d2=num%10
rev = rev*10+d2
num=num//10

d3=num%10
rev = rev*10+d3
num=num//10

print(rev)