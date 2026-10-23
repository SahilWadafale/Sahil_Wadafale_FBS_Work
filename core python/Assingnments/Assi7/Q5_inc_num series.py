for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        if(i==j):
            print(1,end=" ")
    print()