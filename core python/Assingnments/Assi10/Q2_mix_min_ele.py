# Write a program to find maximum and minimum element in a list.

li = [11,33,22,55,44,66]
max_ind  = 0
min_ind  = 0
size = len(li)

for i in range(1,size):
    if li[i]>li[max_ind]:
        max_ind = i
    if li[i]<li[min_ind]:
        min_ind = i
    
print("max element = ", li[max_ind])
print("min element = ", li[min_ind])
