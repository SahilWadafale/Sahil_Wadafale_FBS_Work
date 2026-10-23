# Write a program to create three lists of numbers, their squares
# and cubes

li = [1,2,3,4,5,6]
sqr = []
cube = []

for ele in li[:]:
    sqr.append(ele ** 2)
    cube.append(ele ** 3)

print("List of Numbers::",li)
print("List of Square of Numbers::",sqr)
print("List of Cube of Numbers::",cube)