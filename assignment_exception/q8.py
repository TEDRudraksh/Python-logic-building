try:
    with open("tt.txt","xb") as f:
        f
except FileExistsError as e:
    print("File Already Exist")

finally:
    print("Operation done")