# 3. Create and Write

# Using w+ mode:
# Create a file named notes.txt
# Write 5 lines into it
# Read and display all lines

try:
    with open("notes.txt","w+") as f:
        lines = [
            "okkkk\n",
            "str is good\n",
            "aaggss\n",
            "fourth line\n",
            "fifth line\n"
        ]
        f.writelines(lines)
        print("Operation Done")

except Exception as e:
    print("Error Occured")
    print(e)
