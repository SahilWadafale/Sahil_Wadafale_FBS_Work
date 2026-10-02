num = int(input("Enter number::"))
range1 = int(input("Enter range::"))

for i in range(1,range1+1):
    if(i%num==0):
        print(i,"is divisible by",num)

