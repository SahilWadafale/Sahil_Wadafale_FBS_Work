# import demo2
# def fun1():
#     print("I am from demo1")
#     print(__name__)
# def main():
#     fun1()
# main()


# import demo2
# def fun1():
#     print("I am from demo1")
#     print(__name__)
# if __name__=="__main__":
#     fun1()

import demo2
def fun1():
    print("I am from demo1")
    print(__name__)

    demo2.fun2()
if __name__=="__main__":
    fun1()
