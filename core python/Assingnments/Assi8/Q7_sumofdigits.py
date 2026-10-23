# Write a program to find sum of digits of a number.

def sumOfDigits(n):
    sum = 0
    while n>0:
        rem = n%10
        sum += rem
        n=n//10
    return sum

n = int(input("Enter the value of n: "))
res = sumOfDigits(n)
print("SUm of digits:: ", res)