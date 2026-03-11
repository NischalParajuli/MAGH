# for loop : Data dependent and no infinite loop
# value of i changes every loop


# iteraeble : sequential datatype : groupdata and string data

# a = [1, 2, 5, 6, 8]


# iteration : process of moving from first index to end of the data

# iterator : variable used to perform iteration in iterable


# i is iterator
# a is iterable

# number of datas in iterable = number of loop

# for i in a:
# print(f"Hi {i}")


# use for loop
# create a list of hobbies
# print out statement using each hobbies in the list

# hobbies = ["Football", "Movies", "Video Games", "Coding"]

# for hobby in hobbies:
# print("I like", hobby)

# create a dictionary of username as key and password as value
# Getr the username from user
# check if the username exists in the dict and password is right
# if yes print a statement
# if no print a statement
# use for loop .


# create a dictionary of username as key and password as value
users = {
    "user1": "user123",
    "user2": "user456",
    "user3": "user789",
    "user4": "user324",
    "user5": "user145",
    "user6": "user234"
}

username = input("Enter Username: ")
password = input("Enter Password: ")

for key, value in users.items(): # using .items() to get both key and value at the same time ..
    if key == username and value == password:
        print("Username exists ")
        break
else:
    print("Username does not exists")
