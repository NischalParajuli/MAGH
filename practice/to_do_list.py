# ==========================
# TO-DO LIST PROJECT
# ==========================

# Dictionary to store tasks
to_do_list = {
    'study': [],
    'work': [],
    'workout': []
}

# Menu mapping for categories
menu = {
    "1": 'study',
    "2": 'work',
    "3": 'workout'
}


# --------------------------
# Add Task
# --------------------------
def add_task(to_do_list, menu):
    print("Choose Category:")
    for key, name in menu.items():
        print(f"{key}. {name.capitalize()}")

    choice = input("Enter number: ")
    category = menu.get(choice)

    if category:
        task = input("Write your task: ")
        to_do_list[category].append(task)
        print(f"Task added in {category}!")
    else:
        print("Invalid category choice!")


# --------------------------
# Remove Task
# --------------------------
def remove_task(to_do_list, menu):
    print("Choose Category:")
    for key, name in menu.items():
        print(f"{key}. {name.capitalize()}")

    choice = input("Enter number: ")
    category = menu.get(choice)

    if not category:
        print("Invalid category choice!")
        return

    tasks = to_do_list[category]
    if not tasks:
        print("No tasks in this category!")
        return

    print("Tasks:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

    try:
        task_num = int(input("Enter task number to remove: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"Task removed: {removed_task}")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")


# --------------------------
# Finish Task
# --------------------------
def finish_task(to_do_list, menu):
    print("Choose Category:")
    for key, name in menu.items():
        print(f"{key}. {name.capitalize()}")

    choice = input("Enter number: ")
    category = menu.get(choice)

    if not category:
        print("Invalid category choice!")
        return

    tasks = to_do_list[category]
    if not tasks:
        print("No tasks in this category!")
        return

    print("Tasks:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

    try:
        task_num = int(input("Enter task number to finish: "))
        if 1 <= task_num <= len(tasks):
            finished_task = tasks.pop(task_num - 1)
            print(f"Task Finished: {finished_task}")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")


# --------------------------
# See Tasks
# --------------------------
def see_task(to_do_list, menu):
    print("Choose Category:")
    for key, name in menu.items():
        print(f"{key}. {name.capitalize()}")

    choice = input("Enter number: ")
    category = menu.get(choice)

    if not category:
        print("Invalid category choice!")
        return

    tasks = to_do_list[category]
    if not tasks:
        print("No tasks in this category!")
    else:
        print(f"Tasks in {category}:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


# --------------------------
# Main Menu Loop
# --------------------------
while True:
    print("\nWhat do you want to do?")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. Finish Task")
    print("4. See Tasks")
    print("5. Exit")

    try:
        choice = int(input("Enter number: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if choice == 1:
        add_task(to_do_list, menu)
    elif choice == 2:
        remove_task(to_do_list, menu)
    elif choice == 3:
        finish_task(to_do_list, menu)
    elif choice == 4:
        see_task(to_do_list, menu)
    elif choice == 5:
        print("Exiting program...")
        break
    else:
        print("Invalid option!")

print("\nFinal Tasks:", to_do_list)
