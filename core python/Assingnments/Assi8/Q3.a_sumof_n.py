# Recursion
# def sumOfn(n):
#     if n >= 1:
#         return n + sumOfn(n-1)
#     return 0

# without recursion
def sumOfn(n):
    sum = 0
    for i in range(1,n+1):
        sum +=i
    return sum


n = int(input("Enter a number: "))
print("The sum numbers is:", sumOfn(n))