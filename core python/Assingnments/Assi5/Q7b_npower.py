# b. N + N^2 + N^3+N^4 .....+N^N (here ^ means exponent)

num = int(input("Enter a nth number::"))
N = 0
total_N = 0
for i in range(1,num+1):
    N = num ** i
    total_N += N
print(total_N)

