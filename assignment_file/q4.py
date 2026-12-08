# 4. Append User Input

# Using a+ mode:

# Ask user for a sentence
# Append it to a file
# Display complete file content


try:
    with open("Read.txt","a+") as f:
        data = input("Enter your Sentence")
        f.write(f"\n{data}")
        print("Operation Done")

        f.seek(0)
        print(f.read())

except Exception as e:
    print("Error Occured")
    print(e)
