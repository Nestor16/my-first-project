# 🗒️ TO-DO LIST APP - WITH FILE SAVING!
# Built by Nestor - UPGRADED! 💾

import json # 📦 Helps us save/load our list neatly
SAVE_FILE = "tasks_data.txt" # 📁 Where your list lives forever

tasks = [] # 📦 Your list to store tasks

def save_tasks():
    """💾 Save tasks to a file"""
    with open(SAVE_FILE, "w") as file:
        json.dump(tasks, file)
    print("💾 List saved!\n")

def load_tasks():
    """📁 Load tasks from file when program starts"""
    global tasks
    try:
        with open(SAVE_FILE, "r") as file:
            tasks = json.load(file)
        print(f"📁 Loaded {len(tasks)} task(s) from your save list!\n")
    except FileNotFoundError:
        tasks = []
        print("📋 Welcome! Starting with a fresh list.\n")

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

    print("\n🗒️ YOUR TO-DO LIST:")
    print("-" * 40)
    for index, task in enumerate(tasks, 1):
        status = "✅" if task ["completed"] else"⬜"
        print(f"{index}. {status} {task['description']}")
    print("-" * 40 + "\n")

def mark_complete():
    """Mark a task as done"""
    view_tasks()
    if not tasks:
        return

    try:
        num = int(input("which number did you finish? "))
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
        num = int(input("which number do you want to delete? "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"🗑️ Deleted: {removed['description']}\n")
        else:
            print("❌ That task number doesn't exist!\n")
    except ValueError:
        print("❌ Please type a number!\n")

def show_menu():
    """Display the main menu"""
    print("=" *40)
    print("🗒️ MY TO-DO LIST - MAIN MENU")
    print("=" * 40)
    print("1️⃣ Add a task")
    print("2️⃣ View all tasks")
    print("3️⃣ Mark task a complete")
    print("4️⃣ Delete a task")
    print("0️⃣ Exit & Save")
    print("-" * 40)

def main():
    """Main program loop"""
    load_tasks() # 📁 Load save tasks FIRST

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
            save_tasks()  # 💾 Save BEFORE exiting!
            print("\n 👋 Goodbye! Your tasks are saved. See you next time! ✨")
            break
        else:
            print("❌ Please choose a number between 0 and 4!\n")

# ▶️ Start the app!
if __name__ == "__main__":
    main()





    
