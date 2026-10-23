def divide(li,start,end):
    if start >= end:
        return
    mid = (start+end)//2                          
    divide(li,start,mid)
    divide(li,mid+1,end)
    conqure(li,start,mid,end)


def conqure(li,start,mid,end):
    left = start
    right = mid +1
    temp = []

    while left <= mid and right <= end:
        if li[left] < li[right]:
            temp.append(li[left])
            left += 1
        else:
            temp.append(li[right])
            right += 1

    while left <= mid:
            temp.append(li[left])
            left += 1

    while right <= end:
        temp.append(li[right])
        right += 1

    for k in range(0,len(temp)):
        li[start+k] = temp[k]


li = [12,10,11,35,26,45]

divide(li,0,len(li)-1)
print(li)