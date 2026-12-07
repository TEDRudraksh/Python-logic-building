# Q13. Demonstrate Deadlock

# Create two locks:
# lock1 = Lock()lock2 = Lock()


# Create two threads:
# - Thread 1 acquires lock1 and then tries to acquire lock2.
# - Thread 2 acquires lock2 and then tries to acquire lock1.
# Observe the deadlock. Then fix it by acquiring locks in a consistent order.


from threading import Thread,current_thread,Lock

class Deadlock:

    def __init__(self):
        self.__lock1 = Lock()
        self.__lock2 = Lock()


    def m1(self):
        self.__lock1.acquire()
        print("m1 is executing")
        self.m2()
        print("m2 called")
        self.__lock1.release()


    def m2(self):
        self.__lock2.acquire()
        print("m2 is executing")
        self.m1()
        print("m1 called")
        self.__lock2.release()


dead = Deadlock()

t1 = Thread(target=dead.m1)
t2 = Thread(target=dead.m2)


t1.start()
t2.start()