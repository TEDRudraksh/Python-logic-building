# 5. Cursor Position Practice

# Using tell() and seek():

# Write data to a file
# Print cursor position after each operation
# Move cursor to different locations

try:
    with open("Read.txt","a+") as f:
        data = input("Enter your Sentence")
        f.write(f"\n{data}")
        print(f.tell())
        print("Operation Done")
        f.seek(0)
        print(f.read())

except Exception as e:
    print("Error Occured")
    print(e)