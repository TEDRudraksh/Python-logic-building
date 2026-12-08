# Advanced Level
# 11. In-place Text Editor

# Using r+:

# Modify only specific positions in file
# Example:
# Replace character at position 10


try:

    with open("notepad.txt", "r+") as f:
        postion = int(input("Enter postion"))
        chr = input("Enter what you want to replace")
        f.seek(postion)
        f.write(chr)      
        print("Operation Done")
     
except Exception as e:
    print("Error Occurred:", e)