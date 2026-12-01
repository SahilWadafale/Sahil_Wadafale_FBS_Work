num = int(input("Enter Number"))
isprime=True
for i in range(2,num):
    if(num%i==0):
        isprime=False
        break
else:
    isprime=True


if(isprime):
    print(num, "is prime number")
else:
    print(num, "is not prime number")

# ===========================
# for i in range(2,int(num/2)):
#     if(num%i==0):
#         print("is not prime")
#         break
# else:
#     print("prime no.")