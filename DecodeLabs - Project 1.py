import os

# File name
FILE_NAME = "tasks.txt"

# List to store tasks
tasks = []

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                status, task = line.strip().split("|", 1)
                tasks.append({"task": task, "completed": status == "True"})

# Save tasks to file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(f"{task['completed']}|{task['task']}\n")

# Add task
def add_task():
    task = input("Enter task: ")
    tasks.append({"task": task, "completed": False})
    save_tasks()
    print("✅ Task added successfully!")

# View tasks
def view_tasks():
    if not tasks:
        print("📋 No tasks found.")
        return

    print("\n------ YOUR TASKS ------")
    for i, task in enumerate(tasks, start=1):
        status = "✅ Completed" if task["completed"] else "⏳ Pending"
        print(f"{i}. {task['task']} [{status}]")

# Mark task as completed
def complete_task():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter task number to mark completed: "))
            tasks[num - 1]["completed"] = True
            save_tasks()
            print("🎉 Task marked as completed!")
        except:
            print("❌ Invalid task number.")

# Delete task
def delete_task():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter task number to delete: "))
            removed = tasks.pop(num - 1)
            save_tasks()
            print(f"🗑️ '{removed['task']}' deleted successfully!")
        except:
            print("❌ Invalid task number.")

# Main Program
load_tasks()

while True:
    print("\n==============================")
    print("      TO-DO LIST APP")
    print("==============================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        save_tasks()
        print("💾 Tasks saved successfully.")
        print("👋 Thank you for using the To-Do List App!")
        break

    else:
        print("❌ Invalid choice. Please try again.")