# Q9. Demonstrate race condition

# Create a global variable:
# counter = 0


# Create two threads that increment the counter 1,000,000 times each.
# - Execute without a lock.
# - Execute with a lock.
# - Compare the results.


from threading import Thread,current_thread,Lock

import time

counter = 0
class Task:

    def __init__(self):
        self.lock = Lock()

    # #without lock
    def increase(self):
        global counter
        while counter<=100:
            counter+=1
            print(current_thread().name)

        print("Increase Done")

    # with lock
    def increase(self):
        self.lock.acquire()
        global counter
        while counter<=100:
            counter+=1
            print(current_thread().name)
        print("Increase Done")
        self.lock.release()

        
task = Task()

t1 = Thread(target=task.increase)
t2 = Thread(target=task.increase)

t1.start()
t2.start()


print(counter)

