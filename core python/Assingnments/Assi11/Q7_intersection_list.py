# Python Program to Find the Intersection of Two Lists

li1= [2,3,1,5]
li2= [9,7,5]
insect = []

for ele in li2[:]:
    if ele in li1:
        insect.append(ele)

print(insect)