# Q14. Thread-safe ticket booking

# Create a TicketBooking class.
# - Total available tickets = 10.
# - Create 20 customer threads.
# - Each customer attempts to book one ticket.
# - Only 10 customers should successfully book tickets.
# Use Lock.


from threading import  Thread,current_thread,Lock

class TicketBooking:


    def __init__(self):
        self.__ticket = 0
        self.__lock = Lock()


    def booking(self):
        self.__lock.acquire()
        print("Ticket Booking")

        if self.__ticket<10:
            self.__ticket+=1
            print(current_thread().name)

        else:
            print("no ticket available")
            print(current_thread().name)

        self.__lock.release()


book = TicketBooking()

c1 = Thread(target=book.booking)
c2 = Thread(target=book.booking)
c3 = Thread(target=book.booking)
c4 = Thread(target=book.booking)
c5 = Thread(target=book.booking)
c6 = Thread(target=book.booking)
c7 = Thread(target=book.booking)
c8 = Thread(target=book.booking)
c9 = Thread(target=book.booking)
c10 = Thread(target=book.booking)
c11 = Thread(target=book.booking)
c12 = Thread(target=book.booking)
c13 = Thread(target=book.booking)
c14 = Thread(target=book.booking)
c15 = Thread(target=book.booking)
c16 = Thread(target=book.booking)
c17 = Thread(target=book.booking)
c18 = Thread(target=book.booking)
c19 = Thread(target=book.booking)
c20 = Thread(target=book.booking)



c1.start()
c2.start()
c3.start()
c4.start()
c5.start()
c6.start()
c7.start()
c8.start()
c9.start()
c10.start()
c11.start()
c12.start()
c13.start()
c14.start()
c15.start()
c16.start()
c17.start()
c18.start()
c19.start()
c20.start()
