'''Mini Project:Simple To-Do Manager Using Functional Programming'''

def add_task(task_list, task_name):
    task = {"name": task_name, "completed": False}
    task_list.append(task)
    return task_list

def list_pending(task_list):
    return list(filter(lambda task: not task["completed"], task_list))

def mark_all_completed(task_list):
    return list(map(lambda task: {"name": task["name"], "completed": True}, task_list))

def search_tasks(task_list, keyword):
    return list(filter(lambda task: keyword.lower() in task["name"].lower(), task_list))


tasks = []

while True:
    print("\n--- Simple To-Do Manager ---")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. View Pending Tasks")
    print("4. Mark All as Completed")
    print("5. Search Task")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter task name: ")
        tasks = add_task(tasks, name)
        print("Task added!")

    elif choice == "2":
        print("All Tasks:", tasks)

    elif choice == "3":
        print("Pending Tasks:", list_pending(tasks))

    elif choice == "4":
        tasks = mark_all_completed(tasks)
        print("All tasks marked as completed!")

    elif choice == "5":
        keyword = input("Enter keyword to search: ")
        results = search_tasks(tasks, keyword)
        print("Search Results:", results)

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, try again.")
