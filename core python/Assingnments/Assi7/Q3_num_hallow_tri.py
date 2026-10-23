for i in range(1,6):
    for j in range(1,i+1):
        if(j==1):
            print(1,end=" ")
        elif(i==j):
            print(i,end=" ")
        elif(i==5):
            print(j,end=" ")
        else:
            print(" ",end=" ")

            
        
        # if(j==1):
        #     print(1,end=" ")
        # else:
        #     print(" ",end=" ")
        # if(i==5):
        #     print(i,end=" ")
        # else:
        #     print(" ",end=" ")
        # if(i==j):
        #     print(i,end=" ")
    print()