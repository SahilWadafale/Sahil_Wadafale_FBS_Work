# Python Program to Concatenate Two Dictionaries Into One

dict1 = {1:"java",2:"python"}
dict2 = {3:"cpp",2:"php"}

for ele in dict2:
    dict1[ele] = dict2[ele]

# dict1.update(dict2)

print(dict1)