# d. S = a + a2 / 2 + a3 / 3 + ...... + a10 / 10

a = int(input("Enter a number::"))
total_sum = 0
sum = 0
for i in range(1,a+1):
    sum = (a * i)/i
    total_sum += sum
print(total_sum)

