
# 12. File Merge Program

# Merge contents of 3 files into one file.


try:

    with open("notes.txt", "r+") as f:
        data1 = f.read()
        print("Operation Done")

    with open("notepad.txt", "a+") as f:
        data2 = f.read()
        print("Operation Done")

    with open("notes2.txt", "r+") as f:
        data3 = f.read()
        print("Operation Done")


    with open("merge.txt","a+") as f:
        f.write(data1)
        f.write(data2)
        f.write(data3)
        print("Operation Done")

except Exception as e:
    print("Error Occurred:", e)