# loop:

# While loop : conditional loop (runs until the statement is True )
# condition is rechecked after each time after the execution

# continue : skips current loop and starts new loop
# a = 0
# b = 3
# while a < b:
#   a += 1
#  if a == 2:
#       continue
# print(f"{a} is smaller than {b}")


# break(ends or terminates the loop despite of the condition )
# a = 0
# b = 3
# while a < b:
#  print("A is smaller than B")
#   if a == 1:
#      break
#   a += 1
# print("This is the new line")
a = 0
b = int(input("How many times you want to execute:"))
while a < b:
    num = int(input("Enter number: "))
    if num % 2 == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")
    choice = input("Do you want to continue(yes/no):").strip().lower()
    if choice == "yes":
        continue
    else:
        break


# for loop
