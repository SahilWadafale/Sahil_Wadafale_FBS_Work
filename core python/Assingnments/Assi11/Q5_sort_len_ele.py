# Python Program to Sort a List According to the Length of the Elements
# within the list.

li = [[22,55,44],[1,11],[23,44,77,55]]
size = len(li)
for i in range(1,size):
    for j in range(0,size-i):
        if len(li[j]) > len(li[j+1]):
            li[j], li[j+1] = li[j+1], li[j] 

print(li)