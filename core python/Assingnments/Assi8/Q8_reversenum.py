# Write a program find reverse of a number

def revnum(n):
    rev = 0
    while n>0:
        rem = n%10
        rev = (rev * 10) + rem
        n = n // 10
    return rev

n = int(input("Enter the value of n: "))
res = revnum(n)
print("Reverse number:: ", res)