# 🗒️ TO-DO LIST APP
# Built by Nestor

tasks = [] # 📦 Your list to store tasks

def add_task():
    """Add a new task"""
    task = input("What do you need to do? ")
    tasks.append({"description": task, "completed": False})
    print(f"✅ Added: {task}\n")

def view_tasks():
    """View all tasks"""
    if not tasks:
        print("🗒️ Your list is empty!\n")
        return

    print("\n🗒️ Your TO-DO LIST:")
    print("-" * 40)
    for index, task in enumerate(tasks, 1):
        status = "✅" if task["completed"] else"⬜"
        print(f"{index}. {status} {task['description']}")
    print("-" * 40 + "\n")

def mark_complete():
    """Mark a task as done"""
    view_tasks()
    if not tasks:
        return
    
    try:
        num = int(input("Which number did you finish?"))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["completed"] = True
            print(f"✅ Task {num} marked as complete!\n")
        else:
            print("❌ That task number doesn't exist!\n")
    except ValueError:
        print("❌ Please type a number!\n")

def delete_task():
    """Remove a task from the list"""
    view_tasks()
    if not tasks:
        return
    
    try:
        num = int(input("Which number do you want to delete?"))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print("f🗑️ Deleted: {removed['description']}\n")
        else:
            print("❌ That task number doesn't exist!\n")
    except ValueError:
        print("❌ Please type a number!\n")

def show_menu():
    """Display the main menu"""
    print("=" * 40)
    print("🗒️MY TO-DO LIST - MAIN MENU")
    print("=" * 40)
    print("1️⃣ Add a task")
    print("2️⃣ View all tasks")
    print("3️⃣ Mark task as complete")
    print("4️⃣ Delete a task")
    print("0️⃣ Exit")
    print("-" * 40)

def main():
    """Main program loop"""
    print("\nWelcome to your To-Do List! Let's get organized ✨\n")

    while True:
        show_menu()
        choice = input("Enter your choice (0-4): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_complete()
        elif choice == "4":
            delete_task()
        elif choice == "0":
            print("\n👋 Goodbye! Your tasks are remembered. Have a great day!✨ ")
            break
        else:
            print("❌ Please choose a number between 0 and 4!\n")

# ▶️ Start the app!
if __name__ == "__main__":
    main()
