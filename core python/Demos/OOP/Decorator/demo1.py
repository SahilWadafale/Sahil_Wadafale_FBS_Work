# def login():
#     print("time started")
#     print("login is done!!")
#     print("time stopped")

# def logout():
#     print("time started")
#     print("logout is done!!")
#     print("time stopped")

# def authenticate():
#     print("time started")
#     print("authenticate is done!!")
#     print("time stopped")

# def addition(a, b):
#     c=a + b
#     print("time started")
#     print("addition is done!!",c)
#     print("time stopped")



# print(type(login))
# logout()
# authenticate()
# addition(5, 10)

# ====================================================================

# 1.understand the every function is object of function class

# def fun():
#     pass
# print(type(fun))

# 2. we can stored the function in a variable
# def fun():
#     print("this is fun function")

# res = fun()
# print(res)

# 3. we can pass the function as an argument to another function
# def fun():
#     print("this is fun function")

# def an_fun(func):
#     print("this is another function")
#     func()

# an_fun(fun)

# 4. we can return the function from another function
# def fun():
#     print("this is fun function")

# def an_fun():
#     print("this is another function")
#     return fun

# res = an_fun()
# print(res)

# def demo1():
#     print('I am in demo1')
#     def demo2():
#         print('I am in demo2')
#     return demo2

# res=demo1()
# res()

# 5.closure: closure is a function object that remembers values in enclosing scopes even if they are not present in memory.

# def outer():
#     print("I am in outer function")
#     x=10
#     def inner():
#         print("I am in inner function")
#         print(x)
#     return inner

# res=outer()
# res()


# def fun1(a):
#   print("first function :",a)
#   def fun2():
#     print("second function : ",a)
#   return fun2
# res=fun1(40000)
# res()


# ==================================================

# decorator -> wrapper

# decorator is a function which takes another function as an argument and extends the behavior of the latter function without explicitly modifying it.

# wrapper is a function which is used to wrap another function to extend the behavior of wrapped function without permanently modifying it.



# def auth():
#     print("auth is done!!")

def decorator(func):
    print("decorator is called")
    def wrapper(*args):
        print("time started")
        func(*args)
        print("time stopped")
    return wrapper



# res=decorator(auth)
# res()

@decorator
def auth():
    print("auth is done!!")

auth()