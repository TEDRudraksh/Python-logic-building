try:
    with open("tt.txt","r") as f:
        print(f.read())

except FileNotFoundError as e:
    print("File is not Avaialble")

finally:
    print("Operation done")