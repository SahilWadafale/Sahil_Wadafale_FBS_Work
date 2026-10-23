# Python Program to Add a Key-Value Pair to the Dictionary

dict = {}

num = int(input("How many key-value pair added to dictionary"))


for i in range(num):
    key = input("Enter Key ")
    value = input("Enter value ")
    dict.update({key:value})

# print(type(dict))
print(dict)