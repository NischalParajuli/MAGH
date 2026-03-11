name = input("What is your name? ")
print("==================")
print(f"Hello {name}! Let's play a little game")

# ---------------- Question 1 ----------------
tries = 0
while tries < 3:
    choice1 = input("Do you want to go left or right? ").lower()
    if choice1 == "left":
        print("Congrats! You completed the first challenge \n")
        break
    elif choice1 == "right":
        print("Game Over!  You fell into a trap.")
        exit()  # Ends the game immediately
    else:
        print("Invalid choice. Try again.")
        tries += 1
else:
    print("Too many invalid attempts. Game Over! ")
    exit()

# ---------------- Question 2 ----------------
tries = 0
while tries < 3:
    choice2 = input("Do you want to swim or wait for a boat? ").lower()
    if choice2 == "wait":
        print("Congrats! You advanced to the next level \n")
        break
    elif choice2 == "swim":
        print("Game Over!  The river was too dangerous.")
        exit()
    else:
        print("Invalid answer. Try again.")
        tries += 1
else:
    print("Too many invalid attempts. Game Over! ")
    exit()

# ---------------- Question 3 ----------------
tries = 0
while tries < 3:
    choice3 = input("Which door do you choose? (red/yellow/blue) ").lower()
    if choice3 == "yellow":
        print(" You found the treasure! Congratulations! ")
        break
    elif choice3 in ["red", "blue"]:
        print("Game Over!  Wrong door.")
        exit()
    else:
        print("Invalid choice. Try again.")
        tries += 1
else:
    print("Too many invalid attempts. Game Over! ")
    exit()

tries = 0

while tries < 3:
    choice4 = str(input("Do you want to return by plane or train ? ")).lower()

    if choice4 == "plane":
        print("YAY! You Reached Home safely. ")
        break
    elif choice4 == "train":
        print("Train Derayled ! You are injured :( ")
        exit()
    else:
        print("Invalid Choice")
        tries += 1

else:
    print("Sorry ! You Lost ")
    exit()
