to_do_list = []


# add task

def add_task(to_do_list):
    task = input("Write your task ??  ")
    to_do_list.append(task)
    print("Task Added")

# remove task


def remove_task(to_do_list):
    task = input("Which task do you want to remove ?  ")
    if task in to_do_list:
        to_do_list.remove(task)
        print("Your Task is removed Sucessfully ")
    else:
        print("Task not Found")

# Finish task


def finish_task(to_do_list):
    task = input("Which task do you want to finish ?  ")
    if task in to_do_list:
        to_do_list.remove(task)
        print("Your task is Finished sucessfully")
    else:
        print("Task Not Found ")

        # Front


while True:

    print("What do you you want to do ?")
    print("Add Task")
    print("Remove Task")
    print("Finish Task")
    print("Exit")

    Response = input(">>  ").upper()

    if Response == 'ADD TASK':
        add_task(to_do_list)
    elif Response == 'REMOVE TASK':
        remove_task(to_do_list)
    elif Response == 'FINISH TASK':
        finish_task(to_do_list)
    elif Response == 'EXIT':
        break
    else:
        print("Invalid input")

    print("Current Tasks :--", to_do_list)
