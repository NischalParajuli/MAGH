users = {
    "nischal": {
        "password": "abc123",
        "usertype": "buyer"
    },
    "ram": {
        "password": "ram456",
        "usertype": "seller"
    },
    "sita": {
        "password": "sita789",
        "usertype": "buyer"
    },
    "hari": {
        "password": "hari111",
        "usertype": "seller"
    }
}

products = {
    "p1": {
        "product_name": "Gaming Laptop",
        "price": 80000,
        "description": "16GB RAM, RTX 3050, 512GB SSD",
        "seller": "ram",
        "stock": 5
    },

    "p2": {
        "product_name": "Wireless Headphones",
        "price": 3000,
        "description": "Noise Cancelling, Bluetooth",
        "seller": "ram",
        "stock": 20
    },

    "p3": {
        "product_name": "Mechanical Keyboard",
        "price": 4500,
        "description": "RGB , Blue Switches",
        "seller": "hari",
        "stock": 15
    },

    "p4": {
        "product_name": "Gaming Mouse",
        "price": 2500,
        "description": "16000 DPI, Programmable Buttons",
        "seller": "ram",
        "stock": 25
    },
}

while True:

    username = input("Enter Your username : ")
    password = input("Enter Your password : ")

    if username in users:
        if users[username]["password"] == password:
            print("Login Successful!")

            usertype = users[username]["usertype"]

            if usertype == "buyer":
                print("What Do you want to do?")
                print("1) View Product")
                print("2) Buy Product")

                choose = int(input("1) View or 2) Buy: "))

                if choose == 1:
                    for a, details in products.items():
                        print("Name:", details["product_name"])
                        print("Price:", details["price"])
                        print("Stock:", details["stock"])

                elif choose == 2:
                    product_name = input("Enter Product name: ")

                    product_found = None
                    for a, details in products.items():
                        if details["product_name"].lower() == product_name.lower():
                            product_found = a
                            break

                    if product_found:
                        if products[product_found]["stock"] > 0:
                            products[product_found]["stock"] -= 1
                            print("You bought the product")
                            print("Remaining stock:",
                                  products[product_found]["stock"])
                        else:
                            print("Out of stock!")
                    else:
                        print("Invalid product name")

            elif usertype == "seller":
                print("What do you want to do?")
                print("1) View Products")
                print("2) Add Product")

                choose2 = int(input("1) View or 2) Add : "))

                if choose2 == 1:
                    for b, details in products.items():
                        if details["seller"] == username:
                            print("Name:", details["product_name"])
                            print("Price:", details["price"])
                            print("Stock:", details["stock"])

                elif choose2 == 2:
                    new_id = input("Enter New Product Id: ")
                    name = input("Enter Product Name: ")
                    price = int(input("Enter Price: "))
                    description = input("Enter Description: ")
                    stock = int(input("Enter Stock: "))

                    products[new_id] = {
                        "product_name": name,
                        "price": price,
                        "description": description,
                        "seller": username,
                        "stock": stock
                    }

                    print("Product Added Successfully!")

        else:
            print("Incorrect password")
    else:
        print("Username not found")

    c = input("do you want to continue ? :")
    if c.lower() == "yes":
        continue
    else:
        break
