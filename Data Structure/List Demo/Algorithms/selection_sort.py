def selectionSort(li):
    size = len(li)
    for i in range(0,size-1):
        min_inx = i
        for j in range(i+1,size):
            if li[j]<li[min_inx]:
                min_inx = j
            li[min_inx] , li[i] = li[i] , li[min_inx]

li = [12,25,24,13,25,14,11]

selectionSort(li)

print(li)