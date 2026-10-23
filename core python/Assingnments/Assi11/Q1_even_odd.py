# Python Program to Put Even and Odd elements of a List into two Different
# Lists

li = [1,2,3,4,5,6,7,8,9,10]
even = []
odd = []
for ele in li[:]:
    if ele % 2 == 0:
        even.append(ele)
    else:
        odd.append(ele)

print(even)
print(odd)