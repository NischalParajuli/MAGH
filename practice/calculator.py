print("Welcome! 🧮")
print('Type "quit" anytime to exit.\n')

while True:
    num1 = input("Enter the first number: ")
    if num1.lower() == "quit":
        print("GOODBYE! 👋")
        break

    num2 = input("Enter the second number: ")
    if num2.lower() == "quit":
        print("GOODBYE! 👋")
        break

    # Convert to float after checking quit
    try:
        num1 = float(num1)
        num2 = float(num2)
    except ValueError:
        print("Enter a Valid number")
        continue

    operation = input("Enter the operation (+, -, *, /): ")
    if operation.lower() == "quit":
        print("GOODBYE! 👋")
        break

    # Perform operation with proper checks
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
            print("❌ Cannot divide by zero!\n")
            continue
    else:
        print("❌ Invalid operation! Try again.\n")
        continue

    # Print the result
    print(f"✅ Result: {num1} {operation} {num2} = {result}\n")
