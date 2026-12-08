
# 14. Reverse File Content

# Read file and write reversed content into another file.


try:
    with open("notes.txt", "r+") as f:
        data = f.read()

    with open("rev.txt","a+") as f:
        f.write(data[::-1])
        print("Rev done")

except Exception as e:
    print("Error Occurred:", e)