# Write a program to find the second largest element in the list.

li = [10,22,30,55,44,33]
max_ind = li[0]
sec_max = 0
size = len(li)

for i in range(0,size):
    if li[i] > max_ind:
        max_ind=li[i]
        sec_max = max_ind
    elif li[i] > li[sec_max]:
        sec_max = li[i]

print("Second max element is",sec_max )