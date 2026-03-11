# Mark evaluator
# get mark from user (mark < 100)
# if mark is greater than and equal to 90 and less than 100, print a statement(Exce;lent)
# if mark is greater than and equal to 80 and less than 90, print a statement
# if mark is greater than and equal to 70 and less than 80, print a statement
# if mark is greater than and equal to 60 and less than 70, print a statement
# if mark is greater than and equal to 50 and less than 60, print a statement
# if mark is greater than and equal to 40 and less than 50, print a statement
# if mark is less than 40, then print out a statement
# implement while loop

while True:
    mark = int(input("Enter Your marks (less than 100): "))
    if mark < 0 or mark > 100:
        print("Invalid marks! Please enter between 0 and 100.")
    elif mark >= 90:
        print("Excellent")
    elif mark >= 80:
        print("Very Good")
    elif mark >= 70:
        print("Good")
    elif mark >= 60:
        print("Nice")
    elif mark >= 50:
        print("Average")
    elif mark >= 40:
        print("Can do better!")
    else:
        print("You Failed")
    choice = input("Do you want to evaluate again: ")
    if choice == "yes":
        continue
    else:
        break
