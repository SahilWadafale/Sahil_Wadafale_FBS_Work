# Python Program to Find the Second Largest Number in a List Using Bubble Sort

li = [22,55,1,11,23,44]
size = len(li)
for i in range(1,size):
    for j in range(0,size-i):
        if li[j] > li[j+1]:
            li[j], li[j+1] = li[j+1], li[j] 

print(li[size-2])