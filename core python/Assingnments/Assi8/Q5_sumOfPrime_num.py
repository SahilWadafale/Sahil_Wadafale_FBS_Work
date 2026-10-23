# Sum of all prime numbers between 1 to n

def sumOfPrime(n):
    num = 2
    sum = 0
    inc = 0
    while num > 0:
        for i in range(2,num):
            if num%i == 0:
                break
        else:
            inc += 1
            if (inc == n):
                break
            else:
                sum += num
                print(num)
        num += 1
    return sum



    # sum = 0
    # for i in range(2,n+1):
    #     num = i
    #     for j in range(2,num+1):
    #         if(num%j==0):
    #             break
    #     else:
    #         sum = sum + num
    # return sum

n = int(input("Enter the value of n: "))
res = sumOfPrime(n)
print("SUm of prime num:: ", res)