# Python Program to Merge Two Lists and Sort it

li1 = [2,4,4,1,3,6]
li2 = [2,45,47,8,4,3]

for ele in li2[:]:
    li1.append(ele)

li1.sort()

print(li1)