# Write a program to find print the following Fibonacci series using
# functions:
# 1 1 2 3 5 8 n terms

def fiboSeries(n):
    a=-1
    b=1
    for i in range(1,n+1):
        c = a+b
        print(c,end=" ")
        a,b=b,c

num = int(input("Enter a number :: "))
fiboSeries(num)