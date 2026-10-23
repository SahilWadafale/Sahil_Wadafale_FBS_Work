# c. 1^1 + 2^2 + 3^3+ ...... n^n

# using reccurssion
# def sumOfSqr(n):
#     if n == 0:
#         return 0
#     return n ** n + sumOfSqr(n - 1)

def sumOfSqr(n):
    sum = 0
    for i in range(1,n+1):
        sum += i**i
    return sum


n = int(input("Enter a number: "))

print("The sum is:", sumOfSqr(n))