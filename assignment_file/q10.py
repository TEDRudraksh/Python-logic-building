# 10. Student Record System

# Store records like:

# 101 Rahul 85
# 102 Aman 90

# Features:

# Add student
# Search student
# Update marks

try:

    # with open("student.txt", "w") as f:
    #     data = input("Enter your Sentence")
    #     f.write(f"{data}\n")
    #     print("Operation Done")

    # with open("student.txt", "r+") as f:
    #     target = input("seach student")
    #     for line in f:
    #         item = line.split()
    #         if item[0] == target:
    #             print(item[1])
    #             break
    #     else:
    #         print("Not found")



    with open("student.txt", "r+") as f:
        target = input("Enter student rollno")
        marks = (input("Enter marks"))
        data = f.read()
        data = data.splitlines()
        for line in range(len(data)):
            print(line)
            item = data[line].split()
            print(item)
            if item[0] == target:
                mark = item[2] 
            data[line] = data[line].replace(mark,marks)
            print(data[line])
            break

        with open("student.txt","w") as f:
            for line in data:
                f.write(f"{line}\n")
                f = True
                print("Op done")

        if not f:
            print("Not found")

except Exception as e:
    print("Error Occurred:", e)