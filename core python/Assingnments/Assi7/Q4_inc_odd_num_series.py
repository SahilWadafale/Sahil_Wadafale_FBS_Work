# cnt=1
# ct=2
# for i in range(1,6):
#     for j in range(6,0,-1):
#         if(i==j):
#             print(cnt,end=" ")
#             cnt+=1
#         else:
#             print(" ",end=" ")
#     for j in range(2,6):
#         if(i==j):
#             print(ct,end=" ")
#             ct+=1
#         else:
#             print(" ",end=" ")
#     print()



# for i in range(1,6):
#     for j in range(1,6-i):
#         print(" ",end=" ")
#     for j in range(i):
#         print(i+j,end=' ')
#     for j in range(i):
#         print(i+j,end=' ')
#     for j in range(i-2,-1,-1):
#         print(i+j,end=" ")
#     print()


for i in range(1, 6):

    for j in range(1, 6 - i):
        print(" ", end=" ")

    for j in range(i):
        print(i + j, end=" ")

    for j in range(i - 2, -1, -1):
        print(i + j, end=" ")

    print()

