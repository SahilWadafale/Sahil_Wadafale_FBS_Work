def linearsSearch(li,search_ele):
    for ind in range(0,len(li)):
        if(search_ele == li[ind]):
            return ind
    else:
        return -1

li = [56, 23, 96, 78, 88, 55, 34]
ele = int(input("Enter element::"))

res = linearsSearch(li,ele)

if(res != -1):
    print("Element is present in list at index",res)
else:
    print("Element is not present in list")

