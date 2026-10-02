# the sum of divisor is give number called perfect number
# for ex, 6 is diisible by 2,3,1 then
#     sum of this number is 6


num =  int(input("enter perfect number::"))
sum= 0
for i in range(1,num):
    if(num%i==0):
        sum += i
if(sum==num):
    print("this is perfect number!!")
else:
    print("this is not perfect number!!")