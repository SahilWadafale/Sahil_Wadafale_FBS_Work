# 1. direct import 

# import packagess.module1
# packagess.module1.demo1()

# # 2. alice name import 

# import packagess.module1 as d1
# d1.demo1()
# print(d1.m1)

# # 3. from package.module import member 

# from packagess.module2 import demo2
# demo2()

# # 4. from package.module import members

# from packagess.module2 import demo2,m2
# demo2()
# print(m2)

# # 4. from package.module import all

from packagess.module2 import *
demo2()
print(m2)