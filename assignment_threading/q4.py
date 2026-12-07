# Q4. Identify the current thread

# Create five threads and print:
# - Thread name.
# - Thread ID.
# - Whether the thread is alive.
# - Main thread name.
# Use current_thread(), getName() alternatives where appropriate, ident, and is_alive().


from threading import Thread,current_thread,get_ident

class Task:

    def thread_print(self):
        print(current_thread().name)
        print(current_thread().is_alive())
        print(current_thread().native_id)

task = Task()

t1 = Thread(target=task.thread_print)
t2 = Thread(target=task.thread_print)
t3 = Thread(target=task.thread_print)
t4 = Thread(target=task.thread_print)
t5 = Thread(target=task.thread_print)


t1.start()
t2.start()
t3.start()
t4.start()
t5.start()