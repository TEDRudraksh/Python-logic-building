# Level 2: Intermediate multithreading (9–15)
# Intermediate

# Q10. Implement Lock

# Create a bank account class with:
# balance = 10000



# Create two threads:
# - Thread 1 withdraws ₹7000.
# - Thread 2 withdraws ₹5000.
# Use Lock to prevent inconsistent balance updates.



from threading import Thread,current_thread,Lock

class balance:

    def __init__(self):
        self.__balance = 10000
        self.__lock = Lock()

    def withdraw(self,amount):

        self.__lock.acquire()
        if amount<self.__balance:
            self.__balance-=amount
            print("Amount withdraw")
            print(current_thread().name)
        else:
            print("Insufficent amount")
            print(current_thread().name)
        self.__lock.release()


customer = balance()

t1 = Thread(target=customer.withdraw ,args=[7000])
t2 = Thread(target=customer.withdraw ,args=[5000])
        

t1.start()
t2.start()