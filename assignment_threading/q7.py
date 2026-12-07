
# Q7. Thread using target and class

# Implement the same task using two approaches:
# 1. Thread(target=function)
# 2. Inheriting from Thread class.


from threading import Thread,current_thread
import time

class NumberThread(Thread):

    def run(self):
        for i in range(1,21):
            print(i,current_thread().name)
            time.sleep(1)
            

    def task(self):
        for _ in range(1,10):
            print("Hello")
            time.sleep(1)


obj1 = NumberThread()

t1 = Thread(target=obj1.task)


obj1.start()
t1.start()