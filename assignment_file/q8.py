
# 8. Line Number Writer

# Using a+ mode:

# Append lines like:

# 1. Apple
# 2. Mango
# 3. Banana

# Automatically maintain numbering.

try:
    with open("notes.txt", "a+") as f:
        lines = [
            "\nApple\n",
            "Mango\n",
            "Banna\n"
        ]
        f.writelines(lines)
        print("Operation Done")
     
except Exception as e:
    print("Error Occurred:", e)