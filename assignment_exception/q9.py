try: 
    a = 0.1
    b = 0.2

    assert a + b == 0.3

except AssertionError as e:
    print("Assertion error")

finally:
    print("Operation done")