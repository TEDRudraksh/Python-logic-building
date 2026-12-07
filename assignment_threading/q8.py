# Q8. Sleep and execution

# Create three threads that print their names five times.

# Use time.sleep() with different delays and observe the execution order.



from threading import Thread,current_thread
import time

class Number3(Thread):

    def run(self):
        for _ in range(5):
            print(current_thread().name)
            time.sleep(1)

            

obj1 = Number3()
obj2 = Number3()
obj3 = Number3()

obj1.start()
obj2.start()
obj3.start()
