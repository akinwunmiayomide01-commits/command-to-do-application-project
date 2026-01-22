# TodoCLI - Simple Command Line Todo App

tasks = []


def add_task():
    title = input("Enter task title: ")
    task = {
        "title": title,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!\n")


def view_tasks():
    if not tasks:
        print("No tasks available.\n")
        return

    for index, task in enumerate(tasks):
        status = "✔" if task["completed"] else "✘"
        print(f"{index + 1}. {task['title']} [{status}]")
    print()


def complete_task():
    view_tasks()
    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to complete: "))
        tasks[task_number - 1]["completed"] = True
        print("Task marked as completed!\n")
    except (ValueError, IndexError):
        print("Invalid task number.\n")


def main_menu():
    while True:
        print("==== TodoCLI Menu ====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "_main_":
    main_menu()