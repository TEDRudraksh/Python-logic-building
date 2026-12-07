# Q2. Thread using Thread class

# Create a class NumberThread by inheriting from Thread.
# - Override the run() method.
# - Print numbers from 1 to 20.
# - Create and start three objects of this class.


from threading import Thread,current_thread
import time

class NumberThread(Thread):

    def run(self):
        for i in range(1,21):
            print(i,current_thread().name)
            time.sleep(1)
            


obj1 = NumberThread()
obj2 = NumberThread()
obj3 = NumberThread()

obj1.start()
obj2.start()
obj3.start()


