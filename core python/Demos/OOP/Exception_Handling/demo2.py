# for i in range(1,10):
#     if i == 3:
#         print(i)
#         break
#     else:
#         print(i)
# else:
#     print("Loop completed without break.")

# i=0
# while i <  10:
#     print(i)
#     break
# else:
#     print("Loop completed without break.")

# =====================================

# WAP to add no in list by taking input from user and handle exception in it without using append() method.

try:
    numbers = []
    n = int(input("how many numbers you want to add: "))
    
    for i in range(n):
        num = int(input(f"Enter number {i + 1}: "))
        numbers = numbers + [num]
    
    print("Numbers added:", numbers)
except ValueError:
    print("Invalid input.")
except IndexError as e:
    print(f"Index error occurred: ", e)
except Exception as e:
    print(f"error occurred: ", e)