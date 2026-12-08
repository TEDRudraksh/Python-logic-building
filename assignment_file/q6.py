# Intermediate Level
# 6. Replace Specific Word

# Using r+ mode:

# Replace every occurrence of:

# Python
# with:
# Java

try:

    with open("notes.txt", "r+") as f:
        data = f.read()
    update_data = data.replace("python", "java")

    with open("notes.txt", "w") as f:
        f.write(update_data)
    print("Replaced successfully!")

except Exception as e:
    print("Error Occurred:", e)