import json

tasks = []

print("---- TO DO LIST ----")


def add_new_task():
    activity = input("Type a new task: ")

    try:
        with open('tasks.json', 'r') as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []

    tasks.append({'name': activity, 'status': 'Pending'})

    with open ('tasks.json', 'w') as file:
        json.dump(tasks, file)



def view_tasks():
    print("Current Tasks:")
    print()

    try:
        with open('tasks.json', 'r') as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []

    if len(tasks) == 0:
        print("No tasks have been assigned yet.")
        return

    for i in range(len(tasks)):
        print(f"{i + 1}. {tasks[i]['name']} -> {tasks[i]['status']}")

    print()


def delete_task():

    try:
        with open('tasks.json', 'r') as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []


    try:
        delete = int(input("Type the index of the task that you want to delete: "))
    except ValueError:
        print("Invalid value.")
        return

    if 1 <= delete <= len(tasks):
        removed = tasks.pop(delete - 1)

        with open('tasks.json', 'w') as file:
            json.dump(tasks, file)

        print(f"Task {removed['name']} has been removed.")

    else:
        print("That item is not on the list.")


def edit_task():

    try:
        with open('tasks.json', 'r') as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []

    try:
        edited = int(input("Type the index of the task you want to modify"))
    except ValueError:
        print("Invalid value.")
        return

    if 1 <= edited <= len(tasks):
        new_task = input("Type the new task: ")

        tasks[edited - 1]['name'] = new_task

        with open('tasks.json', 'w') as file:
            json.dump(tasks, file)

        print(f'The task {edited} has been updated!')

    else:
        print('That item is not on the list.')


def assign_completion():
    try:
        with open('tasks.json', 'r') as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []

    try:
        completed = int(input("Type the index of the task that you want to assign completion: "))
    except ValueError:
        print("Invalid value.")
        return

    if 1 <= completed <= len(tasks):
        tasks[completed - 1]['status'] = "Completed!"

        with open('tasks.json', 'w') as file:
            json.dump(tasks, file)

        print(f"The task {completed} has been completed.")
          
    else:
        print("That item is not on the list.")



menu = {1: add_new_task, 2: view_tasks, 3: delete_task, 4: edit_task, 5: assign_completion}


while True:
    try:
        choices = int(input("1 - Add new task\n" \
        "2 - View tasks\n" \
        "3 - Delete task\n" \
        "4 - Edit Task\n" \
        "5 - Assign completion to a task\n" \
        "6 - Quit menu\n" \
        "Choose one option: "))
    except ValueError:
        print("Invalid value, try again...")
        continue

    if choices > 6 or choices < 1:
        print("Invalid answer, try again.")

    elif choices == 6:
        print("Exiting menu...")
        break

    else:
        menu[choices]()
        

