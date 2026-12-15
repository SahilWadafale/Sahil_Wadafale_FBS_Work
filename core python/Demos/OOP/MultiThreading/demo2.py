from time import sleep
from threading import Thread
class Demo1(Thread):
    def fun1(self):
        for i in range(5):
            print("i am from fun1")
            sleep(2)

    def fun2(self,name):
        for i in range(5):
            print(f"i am from fun2, {name}")
            sleep(2)

demo = Demo1()
t1 = Thread(target=demo.fun1)
t2 = Thread(target=demo.fun2,args=("sahil",))
t1.start()
t2.start()
