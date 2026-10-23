# Python Program to Sort the List According to the Second Element in Sublist

li = [[1, 3], [3, 2], [2, 1]]
size  = len(li)

for i in range(0,size):
    for j in range(i+1,size):
        if li[i][1] > li[j][1]:
            li[i] , li[j] = li[j] , li[i]

print(li)