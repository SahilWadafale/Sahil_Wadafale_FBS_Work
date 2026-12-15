from threading import Thread
from time import sleep

from django.core.files.locks import lock

# class sqrcb(Thread):
#     def square(self):
#         for i in range(5):
#             print(i**2)
#             sleep(1)
#     def cube(self):
#         for i in range(5):
#             print(i**3)
#             sleep(1)

# s = sqrcb()
# t1 = Thread(target=s.square)
# t2 = Thread(target=s.cube)
# t1.start()
# t2.start()
# t1.join()
# t2.join()

# =============================================

# def findcube(n):
#     for i in range(n):
#         print(i**3)
#         sleep(1)
# def findsquare(n):
#     for i in range(n):
#         print(i**2)
#         sleep(1)

# t1 = Thread(target=findsquare, args=(5,))
# t2 = Thread(target=findcube, args=(5,))
# t1.start()
# t2.start()


# =============================================



# WAP to print num from 1 to 10 and letters from a to z using multithread.

def print_num():
    for i in range(1, 11):
        print(i)
        sleep(1)
def print_letters():
    for i in range(97, 123):
        print(chr(i))
        sleep(1)

t1 = Thread(target=print_num)
t2 = Thread(target=print_letters)
t1.start()
t2.start()
t1.join()
t2.join()

# t1.setName("Thread 1")
# t2.setName("Thread 2")
# print(t1.getName())
# print(t2.getName())

t1.name="Threading 1"
t2.name="Threading 2"
print(t1.name)
print(t2.name)