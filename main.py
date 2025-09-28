import os
import sys
import json

def main():
    main_options = ("View Tasks", "Add Task", "Change status", "Delete Task", "Exit")
    user_tasks = load_from_file()

    while True:
        clear_terminal()
        print_main_page(main_options)
        handle_command(main_options, user_tasks)

        input()



def print_main_page(options):
    print_head()
    
    for i, option in enumerate(options):
        print(str(i + 1) + '. ' + option)


def print_head():
    print("\nTo Do App\n")


def handle_command(options, user_tasks):
    print("\nChoose an option:")
    user_input = input("> ")

    if not is_valid_enumerate_input(options, user_input):
        print("Invalid option number.\n")
        return

    if user_input == '1':
        view_tasks(user_tasks)
    elif user_input == '2':
        add_task(user_tasks)
    elif user_input == '3':
        change_status(user_tasks)
    elif user_input == '4':
        delete_task(user_tasks)
    elif user_input == '5':
        sys.exit()


def is_valid_enumerate_input(container, user_input):
    try:
        user_input = int(user_input)
    except ValueError:
        return False

    return 1 <= user_input <= len(container)


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        print("\nPress any button to continue...\n")
        return

    clear_terminal()
    print_head()
    
    for i, (task, done) in enumerate(tasks.items(), start=1):
        status = "✅" if done else "❌"
        print(f"{i}. {task} {status}")

    print("\nPress any button to continue...\n")


def add_task(tasks):
    print("\nEnter a task:")
    task = input("> ")

    if task.capitalize() in tasks:
        print("\nThis task already exists!")
        print("\nPress any button to continue...\n")
        return

    tasks[task] = False

    save_to_file(tasks)

    print("\nPress any button to continue...\n")


def change_status(tasks):
    if not tasks:
        print("No tasks available.")
        print("\nPress any button to continue...\n")
        return

    view_tasks(tasks)

    print("\nChoose a task:")
    task_number = input("> ")

    if not is_valid_enumerate_input(tasks, task_number):
        print("Invalid task number.\n")
        return

    task_name = get_task_by_number(tasks, task_number)

    tasks[task_name] = not tasks[task_name]

    save_to_file(tasks)

    print("\nTask status is changed.\n")


def delete_task(tasks):
    if not tasks:
        print("No tasks available.")
        print("\nPress any button to continue...\n")
        return

    view_tasks(tasks)

    print("\nChoose a task (or print 'all')):")
    task_number = input("> ")

    if task_number == "all":
        tasks.clear()
        clear_file()
        return

    if not is_valid_enumerate_input(tasks, task_number):
        print("Invalid task number.\n")
        return

    task_name = get_task_by_number(tasks, task_number)

    del tasks[task_name]

    save_to_file(tasks)

    print("\nTask is deleted.\n")


def get_task_by_number(tasks, task_number):
    task_number = int(task_number)
    return list(tasks.keys())[task_number - 1]


def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')


def save_to_file(tasks):
    with open("data.json", "w") as data:
        json.dump(tasks, data, indent=4)


def load_from_file():
    if not os.path.exists("data.json") or os.path.getsize("data.json") == 0:
        return dict()

    with open("data.json", "r") as data:
        loaded = json.load(data)

    return loaded


def clear_file():
    with open("data.json", "w") as data:
        json.dump({}, data)

if __name__ == '__main__':

    main()