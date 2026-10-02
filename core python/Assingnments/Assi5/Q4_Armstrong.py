# WAP to print Armstrong number within a given range
start = int(input("Enter a start number::"))
End = int(input("Enter a End number::"))

for i in range(start,End+1):
    num = i
    temp=num
    count = 0
    arm = 0
    while(num>0):
        rem = num%10
        count +=1
        num = num // 10
    num=temp
    while(num>0):
        rem = num %10
        arm =arm +( rem ** count)
        # print(arm)
        num = num // 10
    if(temp == arm):
        print(i)
