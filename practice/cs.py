balance = 20000

while True:
    print("\nWelcome to the ATM")
    print("What do You Want to do ")
    print("1. Check balance")
    print("2. Withdraw")
    print("3. Deposit")
    print("4. Exit")

    try:
        choice = int(input("Choose: "))

        if choice == 1:
            print("Your balance is:", balance)

        elif choice == 2:
            withdraw = int(input("How much do you want to withdraw: "))
            if withdraw > balance:
                print("Insufficient balance!")
            else:
                balance -= withdraw
                print("You have withdrawn:", withdraw)
                print("Remaining balance:", balance)

        elif choice == 3:
            depo = int(input("How much do you want to deposit: "))
            balance += depo
            print("Your new balance is:", balance)

        elif choice == 4:
            print("Thank you for using the ATM!")
            break

        else:
            print("Invalid choice! Please choose 1-4.")

    except ValueError:
        print("Invalid input! Please enter a number.")
