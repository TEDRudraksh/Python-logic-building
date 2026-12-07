# Q15. Thread-safe shared counter

# Create a counter class with:
# - increment()
# - decrement()
# - get_value()
# Execute 10 threads, each performing 10,000 operations.

# Ensure the final result is correct using synchronization.



from threading import Thread


class Counter:
    __count = 0

    def incremnet():
        for _ in range(10000):
            Counter.__count+=1

    def decrement():
        for _ in range(10000):
            Counter.__count-=1

    def display(self):
        print(f"Counter : {self.__count}")


count = Counter()

t1 = Thread(target=count.incremnet)
t1 = Thread(target=count.decrement)
t1 = Thread(target=count.display)

t2 = Thread(target=count.incremnet)
t2 = Thread(target=count.decrement)
t2 = Thread(target=count.display)

t3 = Thread(target=count.incremnet)
t3 = Thread(target=count.decrement)
t3 = Thread(target=count.display)

t4 = Thread(target=count.incremnet)
t4 = Thread(target=count.decrement)
t4 = Thread(target=count.display)

t5 = Thread(target=count.incremnet)
t5 = Thread(target=count.decrement)
t5 = Thread(target=count.display)



t1.start()
t2.start()
t3.start()
t4.start()
t5.start()