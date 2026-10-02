# Write a program to print first n prime numbers.

stp = int(input("Enter a number :"))
num= 2
inc = 0
while(num>0):
    # num = numip
    for j in range(2,num):
        if(num%j == 0):
            break
    else:
        inc += 1
        if(inc == (stp+1)):
            break
        else:
            print(num)

    num += 1