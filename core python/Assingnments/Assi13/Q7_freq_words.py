# Python Program to Count the Frequency of Words Appearing in a String Using
# a Dictionary

s = " my name is sahil and my friend name is sairaj and vishu"
words = s.split()
count = 0
dict1  = {}

for w in words:
    if w in dict1:
        dict1[w] += 1
    else:
        dict1[w] = 1


print(dict1)