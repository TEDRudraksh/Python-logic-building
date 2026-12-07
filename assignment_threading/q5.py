
# Q5. Use join()

# Create two threads:
# - First thread prints numbers 1–10.
# - Second thread prints numbers 11–20.
# Ensure the main thread waits until both threads finish before printing Main thread completed.


from threading import Thread,current_thread
import time

class Task:

    def wait(self):

        for i in range(1,11):
            print(i)

    def wait2(self):

        for i in range(11,21):
            print(i)
        

task = Task()

t1 = Thread(target=task.wait)
t2 = Thread(target=task.wait2)


t1.start()
t2.start()
t1.join()
t2.join()

print(current_thread().name)