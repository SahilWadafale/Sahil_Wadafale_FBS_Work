# Write a program to check if entered number is a palindrome or not.

def palindromenum(n):
    temp = n
    rev = 0
    while n>0:
        rem = n%10
        rev = (rev * 10) + rem
        n = n // 10
    if rev == temp:
        return "palindrome"
    else:
        return "not palindrome"

n = int(input("Enter the value of n: "))
res = palindromenum(n)
print("Given number is", res)