tasks_list = []


def add_task():
    task = input("Please fill your task: ")
    tasks_list.append(task)
    print(f"Task [{task}] added successfully!")


def read_task():
    if not tasks_list:
        print("No tasks found!")
    else:
        print("Here are your tasks:")
        for i, task in enumerate(tasks_list, start=1):
            print(f"{i}- [{task}]")


def update_task():
    read_task()
    if not tasks_list:
        return
    task_num = int(input("Enter the task number to update: "))
    new_text = input("Enter the new text: ")
    tasks_list[task_num - 1] = new_text
    print("Task updated successfully!")


def delete_task():
    read_task()
    if not tasks_list:
        return
    task_num = int(input("Enter the task number to delete: "))
    tasks_list.pop(task_num - 1)
    print("Task deleted successfully!")


def mark_as_done():
    read_task()
    if not tasks_list:
        return
    task_num = int(input("Enter the task number to mark as done: "))
    tasks_list[task_num - 1] = tasks_list[task_num - 1] + " [DONE]"
    print("Task marked as done!")


while True:
    print("\n--- TO-DO APP ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark as Done")
    print("6. Exit")
    
    choice = input("Choose an operation (1-6): ")
    
    if choice == "1":
        add_task()
    elif choice == "2":
        read_task()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        mark_as_done()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, please try again.")