def register():
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    try:
        with open("users.txt", "r") as f:
            for line in f.readlines():
                parts = line.strip().split(",")
                if parts[0] == username:
                    print("Username already exists.")
                    return
    except FileNotFoundError:
        pass

    with open("users.txt", "a") as f:
        f.write(f"{username},{password},0\n")
    print("Registered successfully!")


def login():
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    try:
        with open("users.txt", "r") as f:
            for line in f.readlines():
                parts = line.strip().split(",")
                if parts[0] == username and parts[1] == password:
                    print("Login Successful!")
                    return username
    except FileNotFoundError:
        print("No users found. Please register first.")
        return None

    print("Invalid username or password.")
    return None


def ui(username):
    try:
        with open("users.txt", "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("File not found.")
        return

    for i, line in enumerate(lines):
        parts = line.strip().split(",")
        if parts[0] == username:
            try:
                choice = input("1. View | 2. Add | Enter choice: ")

                if choice == "1":
                    print(f"Your balance: {parts[2]}")

                elif choice == "2":
                    amt = int(input("Enter amount to add: "))
                    parts[2] = str(int(parts[2].strip()) + amt)
                    lines[i] = ",".join(parts) + "\n"
                    with open("users.txt", "w") as f:
                        f.writelines(lines)
                    print(f"Total balance: {parts[2]}")

                else:
                    print("Invalid choice.")

            except ValueError:
                print("Please enter a valid number.")
            return


def main():
    while True:
        print("\n1. Register | 2. Login | 3. Exit")
        option = input("Enter option: ")

        if option == "1":
            register()
        elif option == "2":
            user = login()
            if user:
                ui(user)
        elif option == "3":
            print("Thank you ")
            break
        else:
            print("Invalid option.")


main()
