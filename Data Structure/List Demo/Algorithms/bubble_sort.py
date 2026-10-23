def bubbleSort(li):
    size = len(li)

    for i in range(1,size):
        for j in range(0,size-i):
            if(li[j]>li[j+1]):
                li[j] , li[j+1] = li[j+1] , li[j]
        print(li)

li = [12,25,24,13,25,14,11]

bubbleSort(li)