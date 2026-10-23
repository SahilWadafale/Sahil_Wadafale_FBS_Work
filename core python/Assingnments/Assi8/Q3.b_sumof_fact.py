# b. 1!+ 2! + 3! + 4!+..... + n!

# using recursion 
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)

# def sumOfFact(n):
#     if (n>=1):
#         return factorial(n) + sumOfFact(n-1)
#     return 0

# without using recursion 

def fact(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    return fact

def sumOfFact(n):
    sum=0
    for i in range(1,n+1):
        sum += fact(i)
    return sum



n = int(input("Enter a number: "))
print("sum of factorials :", sumOfFact(n))