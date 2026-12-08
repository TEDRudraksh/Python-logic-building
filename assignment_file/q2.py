# 2. Count Characters

# Using r+ mode:

# Open a file
# Read all contents
# Print total number of characters


try:
    with open("Read.txt","r+") as f:
        data = f.read()
        print(len(data))
        print("Operation Done")

except Exception as e:
    print("Error Occured")
    print(e)
