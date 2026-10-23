# Write a program to create a duplicate of an existing list. It should not point to
# same list.

li = [11,22,33,44,55]
duplicate_li = li.copy()

print("Original list:", li)

duplicate_li.append(66)
print("After appending 66 to original list:")
print("Duplicate list:", duplicate_li)

print("Are they the same object?", li is duplicate_li)