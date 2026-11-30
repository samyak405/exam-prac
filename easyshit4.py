class NonNegativeNUmber(Exception):
    pass
    
try:
    num = int(input("Enter a number: "))
    if num < 0:
        raise NonNegativeNUmber("Number must be non-negative.")
    result = 10/num
    print("The result is: ", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")

else:
    print("Division successful.")
finally:
    print("Done")