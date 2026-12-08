# 15. Word Frequency Counter

# Count frequency of each word in a text file.

# Example:

# Python -> 5
# Java -> 2

try:
    with open("rev.txt","r") as f:

        data = f.read()
        f = data.split()
        dic = {}
        for i in f:
            if i in dic:
                dic[i]+=1
            else:
                dic[i] = 1

        print(dic)
        print("Operation done")

except Exception as e:
    print("Error Occurred:", e)