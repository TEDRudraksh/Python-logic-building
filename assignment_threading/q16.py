# Level 3: Advanced multithreading (16–21)
# Advanced
# Q16. Producer-Consumer Problem

# Create two threads:
# - Producer generates numbers from 1 to 10.
# - Consumer consumes the generated numbers.
# Use queue.Queue for thread-safe communication.


from threading import Thread,current_thread,Lock
import time
class Task:
    def __init__(self):
        self.__lock = Lock()

    def consuming_data(self):
        self.__lock.acquire()
        print(f"{current_thread().name } got lock and waiting..")
        self.__lock.release()
        time.sleep(5)
        self.__lock.acquire()
        for _ in range(5):
            print(f"{current_thread().name} consuming data....")
            time.sleep(2)
        self.__lock.release()

    def producing_data(self):
        self.__lock.acquire()
        print(f"{current_thread().name} got lock and producing data..")
        for i in range(1,11):
            print(i)
            print(f"{current_thread().name} producing data..")
            time.sleep(2)
        print("Data produced..")
        self.__lock.release()    

task = Task()
producer = Thread(target=task.producing_data)
consumer = Thread(target=task.consuming_data)

producer.name = "Producer"
consumer.name = "Consumer"

consumer.start()
consumer.join(1)
producer.start()