# Q3. Execute multiple tasks

# Create three functions:
# - download_file() – prints Downloading file.
# - play_music() – prints Playing music.
# - send_email() – prints Sending email.
# Execute all three functions using separate threads.


from threading import Thread
import time

class Task:

    def download_file(self):
        print("Downloading file")
        time.sleep(1)

    def play_music(self):
        print("Playing Music")
        time.sleep(1)

    def send_email(self):
        print("Sending Email")
        time.sleep(1)


task = Task()

t1 = Thread(target=task.download_file)
t2 = Thread(target=task.play_music)
t3 = Thread(target=task.send_email)

t1.start()
t2.start()
t3.start()













