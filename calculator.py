def add(a, b): 
    return a + b #додавання

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError
    return a / b

while True:
    print("\nCalculator")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("0 - Exit")

    choice = input("Choose operation: ")

    if choice == "0":
        break

    try:
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))

        if choice == "1":
            result = add(x, y)
        elif choice == "2":
            result = subtract(x, y)
        elif choice == "3":
            result = multiply(x, y)
        elif choice == "4":
            result = divide(x, y)
        else:
            print("Unknown operation")
            continue

        print("Result:", result)

    except ValueError:
        print("Invalid number")
    except ZeroDivisionError:
        print("Division by zero")
