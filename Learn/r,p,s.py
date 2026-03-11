# sessior, paper, rock
# get 2 inputs from user(s,p,r): user1, user2
# if user1 and user2 input same, print a statement
# if user1 's' and user2 'p', print the winner statement
# if user1 's' and user2 'r', print the winner statement
# if user1 'p' and user2 's', print the winner statement
# if user1 'p' and user2 'r', print the winner statement
# if user1 'r' and user2 's', print the winner statement
# if user1 'r' and user2 'p', print the winner statement
# implement while loop


import random  # gets random choice from the computer

while True:
    choices = ['s', 'p', 'r']

    user = input("Enter s, p, , r or q to quit: ").lower()

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if user == "q":
        print("Game ended")
        break

    if user == computer:
        print("Draw")

    elif user == 's' and computer == 'p':
        print("You win")

    elif user == 'p' and computer == 'r':
        print("You win")

    elif user == 'r' and computer == 's':
        print("You win")

    else:
        print("You lose")
    break
