# Write a program to create a new list from existing list which contains cube of
# each number of list.

li = [1,2,3,4,5]
new_li = []

for ele in li[:]:
    new_li.append(ele**3)

print(new_li)