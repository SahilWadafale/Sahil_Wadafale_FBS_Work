# Write a program to remove duplicates from the list.

li  = [22,11,33,44,55,22,11,44,33,66]
size = len(li)
for ele in li[:]:
    if li.count(ele) > 1:
        li.remove(ele)

print(li)

# we can also use second list for unique elements
# unique = []
# for ele in li:
#     if ele not in unique:
#         unique.append(ele)

# print(unique)