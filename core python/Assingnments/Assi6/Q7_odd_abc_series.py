for i in range(1,6):
    ascii_value = 65
    for j in range(1,6-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(chr(ascii_value),end=" ")
        ascii_value += 1
    for j in range(1,i):
        print(chr(ascii_value),end=" ")
        ascii_value += 1
    print()