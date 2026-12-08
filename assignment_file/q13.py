# 13. Log System

# Using a+:

# Maintain log entries with timestamps.

# Example:

# [10:30] User Login

from datetime import datetime

try:

    with open("log.txt", "a+") as f:
        postion = datetime.now()
        activity = input("Activity")

        f.write(f"{postion},{activity}\n")      
        print("Operation Done")
     
except Exception as e:
    print("Error Occurred:", e)