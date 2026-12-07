# Q6. Thread with arguments

# Create a function that accepts:
# - Student name.
# - Roll number.
# - Marks.
# Execute the function using a thread and pass arguments using args.

from threading import Thread,current_thread
import time
def task(student_name,roll_number,marks):
      print(f"Hello....{student_name},{roll_number},{marks}  : {current_thread().name}")
      time.sleep(1)

t1 = Thread(target=task,args=["Rudra",1122,76])    
t2 = Thread(target=task,args=["Divyansh",2233,67])

t1.name="T1"
t2.name="T2"
t1.start()
t2.start()