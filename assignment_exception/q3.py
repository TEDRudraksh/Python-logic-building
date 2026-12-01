try: 
    a = int(input("Enter 1st Number"))
    b = int(input("Enter 2nd Number"))
    c = a/b
    print(c)
    
except KeyboardInterrupt as e:
    print("Key is pressed ")

finally:
    print("Operation Done")

#keyboard Interrupt