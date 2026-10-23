# Write a program to print all numbers which are divisible by m and n in the
# list.


li = [20,11,33,44,55,22,11,44,33,66]
m = 5
n = 10
for ele in li[:]:
    if ele % n == 0 and ele % m == 0:
        print(ele)

# print(li)