user = {
    "ram": "ram123",
    "user": "user456",
    "admin": "admin89"
}

username = input("Enter your username: ")
password = input("Enter your password: ")

if username in user:
    if user[username] == password:
        print(f"{username} Your password is present.")
    else:
        print("Password doesn't exists.")
else:
    print("Username not found.")


age = int(input("Enter your age: "))


if age >= 18:
    voter_card = input("Do you have a voter card?: ")
    if voter_card == "yes":
        print(" You are eligible to vote.")
    else:
        print("you need voter card to vote.")
else:
    print("You are not eligible.")
