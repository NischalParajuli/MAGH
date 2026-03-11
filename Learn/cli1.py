users = {
    "user1": "user123",
    "user2": "user456",
    "user3": "user789",
    "user4": "user324",
    "user5": "user145",
    "user6": "user234"
}

initial_balance = {
    "user1": 1000,
    "user2": 2000,
    "user3": 1500,
    "user4": 500,
    "user5": 3000,
    "user6": 2500
}

username = input("Enter Username: ")
password = input("Enter Password: ")

if username in users:
    if users[username] == password:
        print("Login Successful!\n")
        print("1) View balance")
        print("2) Add balance")

        choose = int(input("Choose 1 or 2: "))

        if choose == 1:
            print(f"Your balance is: {initial_balance[username]}")

        elif choose == 2:
            amount = int(input("How much do you want to add: "))
            initial_balance[username] += amount
            print(f"New balance is: {initial_balance[username]}")

        else:
            print("Invalid choice")

    else:
        print("Incorrect password")

else:
    print("Username does not exist")
