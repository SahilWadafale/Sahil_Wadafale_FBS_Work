# e. x - x2/3 + x3/5 - x4/7 + .... to n terms

num = int(input("Enter a nth number::"))
total_sum = 0
for i in range(1,num+1):
    sub = (num ** i) / (i+(i-1))
    if(i%2==0):
        total_sum -= sub
    else:
        total_sum += sub
print(total_sum)

