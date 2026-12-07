# Q1. Create your first thread

# Create a program that:
# - Creates two threads.
# - Thread 1 prints numbers from 1 to 10.
# - Thread 2 prints alphabets from A to J.
# - Both threads should execute concurrently.


from threading import current_thread,Thread
import time
class Task:

    def m1(self):
        for i in range(10):
            print(f"{current_thread().name} {i}")
            time.sleep(1) 

    def m2(self):
        for i in range(65,73):
            print(f"{current_thread().name} {chr(i)}")
            time.sleep(1) 


task = Task()
t1 = Thread(target=task.m1)
t2 = Thread(target=task.m2)

t1.name = "Thread Number"
t2.name = "Thread Alpha"

t1.start()
t2.start()