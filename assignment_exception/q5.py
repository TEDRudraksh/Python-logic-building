try: 
    a = int(input("Enter 1st Number"))
    b = int(input("Enter 2nd Number"))
    c = a/b
    print(c)
    
except ArithmeticError as e:
    print("Arithemtic Error Occured")

finally:
    print("Operation Done")
