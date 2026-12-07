# Q11. Multiple threads with one Lock

# Create four threads that access a shared list.

# Each thread should:
# - Acquire a lock.
# - Append 5 elements to the list.
# - Release the lock.
# Verify the final list length.




from threading import Thread,current_thread,Lock

class Length:

    def __init__(self):
        self.__lst = []
        self.__lock = Lock()

    def insert(self,*element):

        self.__lock.acquire()
        
        self.__lst.append(element)
        print(current_thread().name)
        self.__lock.release()

    def display(self):
        print(self.__lst)

lst = Length()

t1 = Thread(target=lst.insert ,args=[1,2,3,4,5])
t2 = Thread(target=lst.insert ,args=[55,66,77,88,99])
        

t1.start()
t2.start()

lst.display()