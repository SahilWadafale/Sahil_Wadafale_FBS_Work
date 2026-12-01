# li=[]
# for i in range(1,1000000):
#     li.append(i)

# print(li)


# def demo():
#     for i in range(1,11):
#         yield i

# d=demo()
# print(next(d))
# print(next(d))
# print(next(d))

# Generator comprehenssion

import sys

li=[i for i in range(1,10000)]
li2=(i for i in range(1,10000))    #generator 

print(sys.getsizeof(li))
print(sys.getsizeof(li2))