# 7. Write a program to solve the following series :
# a. 1! + 2! + 3! + 4! + .....n!

num = int(input("Enter a nth number::"))
fact = 1
total_fact = 0
for i in range(1,num+1):
    fact *= i
    total_fact += fact
print(total_fact)

