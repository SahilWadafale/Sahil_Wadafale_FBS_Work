def binary_search(li,search_ele):
    beg = 0
    end = len(li) - 1


    while beg <= end:
        
        mid = (beg+end)//2
        if li[mid] == search_ele:
            return mid

        elif li[mid] > search_ele:
            beg = mid + 1

        elif li[mid] < search_ele:
            end = mid - 1
    return -1

li = [10,11,22,33,44,55]
search_ele = 22

res = binary_search(li,search_ele)

if(res != -1):
    print("Element is present in list at index",res)
else:
    print("Element is not present in list")