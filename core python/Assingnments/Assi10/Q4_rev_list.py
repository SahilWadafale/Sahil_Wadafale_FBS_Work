# Write a program to reverse the list.

li=[11,22,55,44,33,88]

start  = 0
end = len(li)-1

while 1:
    if start >= end:
        break
    else:
        li[start] , li[end] = li[end] , li[start]
        start += 1
        end -= 1

print(li)