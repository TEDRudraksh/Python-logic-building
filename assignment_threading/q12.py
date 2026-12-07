# Q12. Demonstrate RLock

# Create a class BankAccount.

# Implement:
# - deposit()
# - withdraw()
# - display_balance()
# Make withdraw() call display_balance() internally.

# Use RLock to avoid deadlock when the same thread acquires the same lock again.


from threading import Thread,current_thread,Lock,RLock

class BankAccount:

    def __init__(self):
        self.__balance = 1000
        self.__lock = RLock()


    def deposit(self,amount):

        self.__lock.acquire()
        if amount>1:
            self.__balance+=amount
            print("Amount deposit")
        else:
            print("Invalid amount")
        self.__lock.release()


    def withdraw(self,amount):
        self.__lock.acquire()
        if amount<self.__balance:
            self.__balance-=amount
            print("Amount withdraw")
            self.display()
            print(current_thread().name)
        else:
            print("Insufficent amount")
            self.display()
            print(current_thread().name)
        self.__lock.release()


    def display(self):
        self.__lock.acquire()
        print(f"balance :{self.__balance}")
        self.__lock.release()

customer = BankAccount()

t1 = Thread(target=customer.deposit ,args=[1000])
t3 = Thread(target=customer.deposit ,args=[2000])
t2 = Thread(target=customer.withdraw ,args=[2500])
t4 = Thread(target=customer.display)
        

t1.start()
t4.start()
t3.start()
t2.start()
