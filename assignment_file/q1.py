# 1. Read and Modify First Word

# Using r+ mode:

# Create a file containing:

# Hello World
# Replace Hello with Hi


try:
    with open("Read.txt","r+") as f:
        data = f.read()     
    update_data = data.replace("hello", "hii")

    with open("Read.txt","w") as f:
        f.write(update_data)
        print("Operation Done")

except Exception as e:
    print("Error Occured")
    print(e)











