# Write a program of having n number of elements in the list and find out even
# and odd elements in that list and then create two separate lists which will have
# even elements and other will have odd elements.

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