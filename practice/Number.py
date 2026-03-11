import random
life = 5

number = random.randint(0, 15)

guess = int(input("Guess a number between 0 to 15: "))

while guess != number and life > 0:

    life = life - 1
    print("Life Remaining:", life)

    if life == 0:
        print("Game Over! The number was:", number)
        break

    if guess < number:
        print("Little bit higher")
    if guess > number:
        print("Little bit lower")

    guess = int(input("Try again: "))

if guess == number:
    print("Bang! You are Correct")
