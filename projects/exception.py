# Exception handling

# try:
#     a = int(input("Enter a number : "))
#     print(a + 1)
# except ValueError:
#     print("Invalid input")
# except NameError:
#     print("B is not defined ")
# except:
#     print("Except Block")


# simple calculator using loop and exception handling and functions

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
            print("Invalid number! Please enter numeric values only.\n")

        except ZeroDivisionError:
            print("Cannot divide by zero!\n")

        except Exception as e:
            print("Unexpected error:", e)

main()