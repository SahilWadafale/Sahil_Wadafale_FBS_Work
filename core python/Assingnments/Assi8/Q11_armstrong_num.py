# WAP to check if a given number is Armstrong number or not. For
# each task create separate functions.

def armstrongNum(n):
    count = 0
    temp = n
    armnum = 0
    while n>0:
        rem = n%10
        count += 1
        n = n // 10
    n = temp
    while n>0:
        rem = n%10
        armnum += rem ** count
        n= n // 10

    if temp == armnum:
        return "Armstrong Number"
    else:
        return "Not Armstrong Number"

n = int(input("Enter the number: "))
res = armstrongNum(n)
print("given number is", res)
