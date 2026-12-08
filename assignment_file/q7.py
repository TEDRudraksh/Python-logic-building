# 7. Copy File Content

# Using file modes:

# Read one file
# Write contents into another file

try:

    with open("notes.txt", "r+") as f:
        data = f.read()

    with open("notes2.txt", "w") as f:
        f.write(data)
    print("COPY successfully!")

except Exception as e:
    print("Error Occurred:", e)