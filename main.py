import json
from datetime import datetime

tasks = []   #We used list because,“We need random access + flexibility, not strict order rules” and we can organize data related to the data together

def save_tasks():
    with open("data.json", "w") as file:
        json.dump(tasks, file)


def load_tasks():
    global tasks
    try:
        with open("data.json", "r") as file:
            tasks = json.load(file)
    except:
        tasks = []

def show_menu():
    print("\n--- Task Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Sort Tasks by Priority")
    print("6. Exit")


def add_task():
    title = input("Enter task title: ").strip()

    if title == "":
        print("Task cannot be empty!")
        return
#why dictionaries..??
#Key-value structure → easy to understand
#Flexible → can add more fields later
#we could use list and strings , but not effective at all
    priority = input("Enter priority (High/Medium/Low): ").capitalize()

    if priority not in ["High", "Medium", "Low"]:
        print("Invalid priority! Setting to Low by default.")
        priority = "Low"
    deadline = input("Enter deadline (YYYY-MM-DD): ")

    task = {
        "title": title,
        "completed": False,
        "priority": priority,
        "deadline": deadline
    }

    tasks.append(task)# adds tasks to the list
    save_tasks() 
    print("Task added successfully!")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
                                     #range(len()) → index → then access element
                                     # enumerate() → index + element directly
    print("\nYour Tasks:")
    from datetime import datetime
    today = datetime.today().date()

    for i, task in enumerate(tasks):    #why enumerate..?? It gives you:index (i) and value (task), it gives the value directly
        priority = task.get("priority", "Low")
        deadline = task.get("deadline", "No deadline")
        status = "Completed" if task["completed"] else "Pending"
        try:
            deadline_date = datetime.strptime(task["deadline"], "%Y-%m-%d").date()

            if not task["completed"] and deadline_date < today:
                status = "Overdue"

        except:
            pass
        print(f"{i+1}. {task.get('title','No Title')} [{status}] ({priority}) - Due: {deadline}")
def mark_completed():
    view_tasks()

    if not tasks:
        return
# why try and except...?? “Users will make mistakes, handle them gracefully”, without it the program crashes
    try:
        task_num = int(input("Enter task number to mark complete: "))

        if task_num < 1 or task_num > len(tasks):
            print("Invalid task number!")
            return

        if tasks[task_num - 1]["completed"]:
            print("Task already completed!")
        else:
            tasks[task_num - 1]["completed"] = True
            save_tasks()
            print("Task marked as completed!")
#what if the user enters "abc"...its a wrong input , since we have given 'int'input, at this time try and except handles well
    except ValueError:
        print("Please enter a valid number!")


def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        task_num = int(input("Enter task number to delete: "))

        if task_num < 1 or task_num > len(tasks):
            print("Invalid task number!")
            return

        confirm = input("Are you sure you want to delete? (yes/no): ").lower() #converts the user input case to lower case 

        if confirm == "yes":
            removed_task = tasks.pop(task_num - 1)
            save_tasks()
            print(f"Deleted task: {removed_task['title']}")
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Please enter a valid number!")

def sort_tasks():
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    tasks.sort(key=lambda task: priority_order[task.get("priority", "Low")])
    print("Tasks sorted by priority!")


# Main loop

#why load_tasks() before while loop..???why not inside while loop..??
#Repeated loading (wasteful)
# File is read every loop
# Slows program

load_tasks()
while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_completed()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        sort_tasks()
    elif choice == "6":
        print("Exiting program...")
        break