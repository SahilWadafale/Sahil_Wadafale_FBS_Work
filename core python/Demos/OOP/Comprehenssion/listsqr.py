li = [1,2,3,4,5,6,7,8,9,10]
li2=[]

# Transfroming of data

# list ele sqr
# for ele in li[:]:
#     li2.append(ele ** 2)

# using comprehenssion
# li2 = [i**2 for i in li]
# ======================================

# list ele add 20
# for ele in li[:]:
#     li2.append(ele + 20)

# li2 = [i+20 for i in li]
# ======================================

# for ele in li[:]:
#     li2.append(ele ** 3)

# li2 = [i**3 for i in range(1,11)]

# print(li2)

# ======================================

# for ele in li[:]:
#     if ele%2 == 0:
#         li2.append("even")
#     else:
#         li2.append("odd")


# li2 = []
# print(li2)

# li2 = ["even" if i%2==0 else "odd" for i in li]
# print(li2)


# ======================================
# nested
# li2 = []
# for i in range(1,4):
#     for j in range(1,4):
#         li2.append((i,j))
# print(li2)

# li2 = [(i,j) for i in range(1,4) for j in range(1,4)]
# print(li2)


# ======================================

# wap to create list of vowels present ina string 
# str= "i am good in coding"
# li=["a","e","i","o","u"]
# li2=[]

# for i in str:
#     if i in li:
#         li2.append(i)


# li2={i for i in str if i in "aeiouAEIOU"}    #set cpmprehenssion
# print(li2)

# ======================================



# filtering of data

# li2 = []
# for i in li:
#     if i%2!=0:
#         li2.append(i**2)

# li2 = [i**2 for i in li if i%2!=0]

# print(li2)


