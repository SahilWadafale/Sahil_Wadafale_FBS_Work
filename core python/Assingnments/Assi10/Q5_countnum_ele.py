# Accept a number from user and check if this element is present in the list or
# not. Also tell how many times it is present in the list.

li = [11,22,33,55,44,66,22,33]
count = 0
num = int(input("Enter number:: "))

for i in range(len(li)):
    if num == li[i]:
        count += 1

if count == 0:
    print("element is not present in the list")
else:
    print(count,"element is present in the list")

