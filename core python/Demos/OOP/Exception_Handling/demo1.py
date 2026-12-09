# take a two num from user and perform division operation on them
# # what is exception handling in python?
# Exception handling is a mechanism in Python that allows you to handle errors and exceptions that may occur during the execution of your code.

### what is error?
# - error occured in your when there is mistake in your code. It can be syntax error, logical error or runtime error.
# ex:   if i == 3
            # print(i)
### what is bug?
    # - when there is problem in system then bug is occured. It can be hardware bug or software bug.

### what is exception?
    # - exception is unwanted situation occured in your code. It can be handled by using exception handling mechanism.

# why we need exception handling?
#     - to handle unwanted situation in your code and to avoid program crash.
#     - to run our program runs smoothly without any interruption.

## to handle the exception we need :
# 1. try block
# 2. except block
# 3. finally block
# 4. else block
# 5. raise keyword

## type of exception :
    # 1.built-in exception
    # 2.user defined exception
#  exception class is base class all exceptions are derived from base exception class.
# note: - always write generalized exception below the specific exception.


## heirarchy of exception in python?
    # - base Exception
        # - Exception
            # - ArithmeticError
                # - ZeroDivisionError
                # - OverflowError
                # - UnderflowError
            # - LookupError
                # - IndexError
                # - KeyError
            # - ValueError


# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     result = num1 / num2
#     print("Result: ", result)
# except ZeroDivisionError as e:
#     print("Error: Division by zero is not allowed.", e)
# except ValueError as e:
#     print("Error: Invalid input. Please enter numeric values.", e)
# except Exception as e:
#     print("An unexpected error occurred:", e)

# else block is executed when there is no exception in try block. It is optional block.
# finally block is executed always whether there is exception or not. It is optional block.

### else & finally block 

# import sys

# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     result = num1 / num2
#     print("Result: ", result)
# except ZeroDivisionError as e:
#     print("Error: Division by zero is not allowed.", e)
# except ValueError as e:
#     print("Error: Invalid input. Please enter numeric values.", e)
# except Exception as e:
#     print("An unexpected error occurred:", e)
# else:
#     print("Division operation completed successfully.")
# finally:
#     sys.exit(0)         # when we use sys.exit() then finally block will not be executed. It will terminate the program immediately.
#     print("Execution of the program is complete.")

# raise 
# raise keyword is used to raise an exception manually. It can be used to raise built-in exceptions or user-defined exceptions.

# try:
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
    
#     if num2 <= 0:
#         raise Exception("zero se divide nahi kar sakte") 
#     else:
#         result = num1 / num2
#         print("Result: ", result)
# except Exception as e:
#     print(e)

# user defined exception 
# user defined exception is a custom exception that is defined by the user. It can be used to raise specific exceptions that are not covered by built-in exceptions.

from userdef import Ageerror
try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise Ageerror(age)
    else:
        print("You are eligible to coding.")
except Ageerror as e:
    print(e)