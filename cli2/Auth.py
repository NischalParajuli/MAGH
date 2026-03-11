def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    try:
        # with opens and closes the file automatically and we dont have to write.close() and also handles any potential errors
        with open("users.txt", "r") as f:
            for line in f.readlines():
                parts = line.strip().split(",")
                if parts[0] == username and parts[1] == password:
                    print("Login Successful")
                    return username, parts[2]
    except FileNotFoundError:
        print("File not found.")
        return None, None

    print("Invalid username or password.")
    return None, None


def view_all_products():
    try:
        with open("products.txt", "r") as f:
            for line in f.readlines():
                parts = line.strip().split(",")
                print(
                    f"Name: {parts[1]} | Price: {parts[2]} | Stock: {parts[5]}")
    except FileNotFoundError:
        print("Products file not found.")


def buy_product():
    product_name = input("Enter Product name: ")

    try:
        with open("products.txt", "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("Products file not found.")
        return

    for i, line in enumerate(lines):
        parts = line.strip().split(",")
        if parts[1].lower() == product_name.lower():
            if int(parts[5].strip()) > 0:
                parts[5] = str(int(parts[5].strip()) - 1)
                lines[i] = ",".join(parts) + "\n"
                with open("products.txt", "w") as f:
                    f.writelines(lines)
                print("You bought the product")
                print(f"Remaining stock: {parts[5]}")
            else:
                print("Out of stock!")
            return

    print("Invalid product name.")


def view_seller_products(username):
    try:
        with open("products.txt", "r") as f:
            found = False
            for line in f.readlines():
                parts = line.strip().split(",")
                if parts[4] == username:
                    print(
                        f"Name: {parts[1]} | Price: {parts[2]} | Stock: {parts[5]}")
                    found = True
            if not found:
                print("You have no products.")
    except FileNotFoundError:
        print("Products file not found.")


def add_product(username):
    new_id = input("Enter New Product ID: ")
    name = input("Enter Product Name: ")
    price = input("Enter Price: ")
    description = input("Enter Description: ")
    stock = input("Enter Stock: ")

    with open("products.txt", "a") as f:
        f.write(f"{new_id},{name},{price},{description},{username},{stock}\n")
    print("Product Added Successfully")


def buyer_menu():
    print("\n1. View Products | 2. Buy Product")
    choice = input("Enter choice: ")

    if choice == "1":
        view_all_products()
    elif choice == "2":
        buy_product()
    else:
        print("Invalid choice.")


def seller_menu(username):
    print("\n1. View My Products | 2. Add Product")
    choice = input("Enter choice: ")

    if choice == "1":
        view_seller_products(username)
    elif choice == "2":
        add_product(username)
    else:
        print("Invalid choice.")


def main():
    while True:
        username, usertype = login()

        if username:
            if usertype == "buyer":
                buyer_menu()
            elif usertype == "seller":
                seller_menu(username)

        c = input("\nDo you want to continue? (yes/no): ")
        if c.lower() != "yes":
            print("Thank you")
            break


main()
