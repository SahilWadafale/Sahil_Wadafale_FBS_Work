# def func(n):
#     print("Recursive Function")
#     if n > 1:
#         func(n - 1)
# n=5
# func(n)


# def sumofseries(n):
#     if n == 1:
#         return 1
#     else:
#         return n + sumofseries(n - 1)

# print(sumofseries(5))

# factorial series
# def fact1(n):
#     if n > 0:
#         return n * fact1(n-1)
#     return 1

# print(fact1(5))

# seperate digit of number using recursion


def seperate_num(n):
    if n > 0:
        seperate_num(n//10)
        print(n%10)

print(seperate_num(123))

