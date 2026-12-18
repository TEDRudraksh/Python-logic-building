# Level 3: Advanced multithreading (16–21)
# Advanced
# Q16. Producer-Consumer Problem

# Create two threads:
# - Producer generates numbers from 1 to 10.
# - Consumer consumes the generated numbers.
# Use queue.Queue for thread-safe communication.


from threading import Thread, current_thread
from queue import Queue
import time


# class Task:

#     def __init__(self):
#         self.__queue = Queue()

#     def producing_data(self):

#         for i in range(1, 11):

#             print(f"{current_thread().name} producing: {i}")

#             self.__queue.put(i)

#             time.sleep(1)

#         self.__queue.put(None)

#     def consuming_data(self):

#         while True:

#             data = self.__queue.get()

#             if data is None:
#                 self.__queue.task_done()
#                 break

#             print(f"{current_thread().name} consuming: {data}")

#             time.sleep(2)

#             self.__queue.task_done()


# task = Task()

# producer = Thread(
#     target=task.producing_data,
#     name="Producer"
# )

# consumer = Thread(
#     target=task.consuming_data,
#     name="Consumer"
# )

# producer.start()
# consumer.start()

# producer.join()
# consumer.join()

# print("All tasks completed!")



class Task:

    def __init__(self):
        self.__queue = Queue()


    def producer(self):

        for i in range(1,10):
            print(f"{current_thread().name} Producing {i}")

            self.__queue.put(i)
            time.sleep(1)

        self.__queue.put(None)


    def consumer(self):

        while True:

            data = self.__queue.get()

            if data is None:
                self.__queue.task_done()
                break

            print(f"{current_thread().name} Consuming {data}")
            time.sleep(1)

            self.__queue.task_done()


task = Task()

producer = Thread(target=task.producer,name = "producer")
consumer = Thread(target=task.consumer,name = "consumer")

producer.start()
consumer.start()

producer.join()
consumer.join()

print("complete")