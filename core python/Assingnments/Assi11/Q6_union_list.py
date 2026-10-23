# Python Program to Find the Union of two Lists

li1= [2,3,1,5]
li2= [9,7,5]

for ele in li2[:]:
    if ele not in li1:
        li1.append(ele)

print(li1)