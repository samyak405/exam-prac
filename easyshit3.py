try :
    a=int(input("Enter a number: "))
    b=int(input("Enter another number: "))
    c=a/b
    print("The result is: ", c)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")
else:
    print("Division unsuccessful.")
finally:
    print("Execution completed.")