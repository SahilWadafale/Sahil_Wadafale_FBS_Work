# 1. read FIle 
# f = open("abc.txt",'r')
# # d=f.read()
# # d=f.readline()
# d=f.readlines()
# print(d)

# 2.write File 
# f = open("abcd.txt",'w')
# d=f.write("i am from ytl")
# d=f.writelines(["MI won \n","RCB won"])
# print(d)

# 3. appned file
# f = open("abcd.txt",'a')
# d=f.write("i am from ytl")
# d=f.writelines(["MI won \n","RCB won"])

# ======================================================
# handling Exception 
# try:
#     with open("aebc.txt",'r') as f:
#         print(f.read())
# except Exception as e:
#     print("file nahi ahe....",e)
# ==========================================================

# r+

# f = open("abcd.txt",'r+')
# print(f.read())
# print(f.tell())
# f.seek(15)
# print(f.tell())
# f.write("\n i am from java full stack")

# w+ 

# with open("abcd.txt",'w+') as f:
#     f.writelines(["I am good in Java","\n I am good in DSA"])
#     print(f.tell())
#     f.seek(0)
#     print(f.read())

# a+ 

with open("abcd.txt",'a+') as f:
    print(f.tell())
    f.seek(0)
    print(f.read())
    f.write("MI WON")