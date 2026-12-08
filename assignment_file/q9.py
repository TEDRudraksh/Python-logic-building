# 9. Mini Notepad

# Create menu:

# 1. Write File
# 2. Append File
# 3. Read File
# 4. Exit

# Use proper file modes for each option.

try:

    with open("notepad.txt", "w") as f:
        data = input("Enter your Sentence")
        f.write(f"{data}")
        print("Operation Done")

    with open("notepad.txt", "a+") as f:
        data = input("Enter your Sentence")
        f.write(f"\n{data}")
        print("Operation Done")

    with open("notepad.txt", "r+") as f:
        f.seek(0)
        print(f.read())       
        print("Operation Done")
     
except Exception as e:
    print("Error Occurred:", e)