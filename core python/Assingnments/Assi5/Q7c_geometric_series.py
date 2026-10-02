# c. Find the sum of a geometric series from 1 to n where the common ratio is 2.

num = int(input("Enter a number::"))
r = 2
a=1
total_sum = 0
for i in range(num):
    geo = a * (r ** i)
    total_sum += geo
print(total_sum)