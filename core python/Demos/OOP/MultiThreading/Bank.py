from threading import Thread,Lock
from time import sleep

class Bank:
    balence = 1000
    lock = Lock()
    def withdraw(self,amount):
        self.lock.acquire()
        if self.balence >= amount:
            print("proccessing withdraw",amount)
            self.balence -= amount
            print(f"withdraw completed, {amount} remaining balence: {self.balence}")
        else:
            print(f"insufficient balence: {amount} remaining balence: {self.balence}")
        self.lock.release()

b1 = Bank()
t1 = Thread(target=b1.withdraw,args=(700,))
t2 = Thread(target=b1.withdraw,args=(500,))
t1.start()
t2.start()
t1.join()
t2.join()
print("final balence:",b1.balence)
