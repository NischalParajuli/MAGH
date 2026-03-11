
print('Type "quit" to exit.\n')

while True:

    num1 = input("Enter the first number: ")
    if num1.lower() == "quit":
        print("Thank you ")
        break

    num2 = input("Enter the second number: ")
    if num2.lower() == "quit":
        print("Thank you ")
        break
# converts string into float 
    num1 = float(num1)
    num2 = float(num2)

    operation = input("Enter the operation (+, -, *, /): ")
    if operation.lower() == "quit":
        print("Thank You ")
        break

    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            print(" Cannot divide by zero\n")
            continue
    else:
        print("Invalid\n")
        continue

    print(f"Result: {num1} {operation} {num2} = {result}\n")
