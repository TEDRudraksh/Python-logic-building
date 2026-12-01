try:
    with open("tt.txt","r") as f:
        print(f.read())

except OSError as e:
    print("OS Error Occured")

finally:
    print("Operation done")