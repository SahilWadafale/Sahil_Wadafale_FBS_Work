num=int(input("Enter NUmber::"))

a=-1
b=1

for i in range(num+1):
    c=a+b
    print(c,end=" ")
    a,b=b,c