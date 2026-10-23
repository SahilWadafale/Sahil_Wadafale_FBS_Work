# Write a program to remove all occurrences of a given element in the list.

li = [22,11,33,44,55,22,11,44,33,66]
element = 33
for ele in li[:]:
    if ele == element:
        li.remove(ele)

print(li)