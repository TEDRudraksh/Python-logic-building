try: 
    a = int(input("Enter 1st Number"))
    b = int(input("Enter 2nd Number"))
    c = a/b
    print(c)
    
except ValueError as e:
    print(e)

finally:
    print("Operation Done")


#Value Error