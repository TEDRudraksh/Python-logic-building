try: 
    a = int(input("Enter 1st Number"))
    b = int(input("Enter 2nd Number"))
    c = a/b
    print(c)
    msg = "Hello your result is "
    result = msg + c    

except TypeError as e:
    print("type error occured ")

except Exception as e:
    print(e)
    
finally:
    print("Operation Done")

