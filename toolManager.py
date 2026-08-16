def show_menu():  #I am defining (def) the reusable block of code(function) show_menu
    print("\n---TO-DO LIST---")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Save and exit")


# since functions are reusable code, this menu will be shown repeatedly all throughout


def view_tasks(task_list):  #changed from 'tasks' to 'task_list'
    if not task_list:  #checks if list is empty
        print("\nNo tasks yet!")
    else:
        print("\nYour tasks:")
        for i, task in enumerate(task_list, start=1):  #enumerate(tasks, start=1) gives each task a numbered position
            print(f"{i}. {task}")


def add_task(task_list):  #changeed parameter name
    task = input("Enter new task:").strip()  #.strip() removes extra spaces
    if task:  #ensures we dont add blank tasks
        task_list.append(task)  #adds to the end of the list
        print(f"Added:{task}")
    else:
        print("Task not added!")


def remove_task(task_list):
    view_tasks(task_list)  #reuse it so the user can see the numbers
    if not task_list:
        return
    try:  #prevents crash if the user types in letters
        num = int(input("Enter task to remove:"))
        if 1 <= num <= len(task_list):
            removed = task_list.pop(num - 1)  #removes index(lists are 0-based, user sees 1-based)
            print(f"Removed:{removed}")
        else:
            print("Invalid number!")
    except ValueError:  #except prevents crash incase user types in letters
        print("Please enter a number!")


def save_tasks(task_list, filename="tasks.txt"):
    with open(filename, "w") as file:  #automatically closes the file...'w' mode writes
        for task in task_list:
            file.write(task + '\n')
    print("Tasks saved!")


def load_tasks(filename="tasks.txt"):
    task_list = []
    try:
        with open(filename, "r") as file:  # automatically closes the file...'r' mode reads
            for line in file:
                task_list.append(line.strip())  #line.strip() removes the newline character \n
    except FileNotFoundError:  #handles first run(no saved files)
        #No saved file yet - that's fine
        pass
    return task_list


def main():
    task_list = load_tasks()

    while True:
        show_menu()
        choice = input("Enter option:").strip()

        if choice == "1":
            view_tasks(task_list)
        elif choice == "2":
            add_task(task_list)
        elif choice == "3":
            remove_task(task_list)
        elif choice == "4":
            save_tasks(task_list)
            print("Goodbye!")
            break
        else:
            print("Invalid option! Try 1-4")


if __name__ == "__main__":
    main()