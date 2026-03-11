# Type of Arguments

# Positional Arguments

# def add(num1,num2):      # num1, num2 are parameter
#    print(f"Number 1 :{num1}")
#    print(f"Number 2 :{num2}")

# a = 10
# b = 1
# add(a, b)

# Keyword Argumets

# def add(name,age):      # num1, num2 are parameter
#    print(f"Name :{name}")
#    print(f"Age :{age}")

# nam = "ram"
# ag = "25"
# add()

# Default Arguments

# def add(name="DEF", age="18"):      # num1, num2 are parameter
#     print(f"Name :{name}")
#     print(f"Age :{age}")


# nam = "ram"
# ag = "25"
# add()
def calculate(num1, num2, operation):
    if operation == "+":
        return num1 + num2
    elif operation == "-":
        return num1 - num2
    elif operation == "*":
        return num1 * num2
    elif operation == "/":
        return num1 / num2
    else:
        return None


def main():
    print('Type "quit" to exit.')

    while True:
        try:
            num1 = input("Enter the first number: ")
            if num1.lower() == "quit":
                print("Thank you")
                break

            num2 = input("Enter the second number: ")
            if num2.lower() == "quit":
                print("Thank you")
                break

            num1 = float(num1)
            num2 = float(num2)

            operation = input("Enter the operation (+, -, *, /): ")
            if operation.lower() == "quit":
                print("Thank you")
                break

            result = calculate(num1, num2, operation)

            if result is None:
                print("Invalid operation\n")
                continue

            print(f"Result: {num1} {operation} {num2} = {result}")

        except ValueError:
            print("Invalid number!")

        except ZeroDivisionError:
            print("Cannot divide by zero")


main()
