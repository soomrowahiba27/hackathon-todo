# src/main.py
from storage import TaskStorage
from models import Task
def display_menu():
    print("\n=== MY TODO APP ===")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")
    
    choice = input("Enter your choice (1-6): ")
    return choice

def main():
    # Load storage (In-memory)
    storage = TaskStorage()
    print("🚀 Todo App Started! (Phase 1)")

    while True:
        choice = display_menu()

        if choice == '1':
            # Add Task
            title = input("Enter Task Title: ")
            desc = input("Enter Description (Press Enter to skip): ")
            task = storage.add_task(title, desc)
            print(f"✅ Task Added! ID: {task.id}")

        elif choice == '2':
            # View Tasks
            tasks = storage.get_all_tasks()
            if not tasks:
                print("⚠️  No tasks found. Add one first!")
            else:
                print("\n--- YOUR TASKS ---")
                for t in tasks:
                    status_icon = "✅" if t.status == "completed" else "⏳"
                    print(f"{status_icon} [{t.id}] {t.title}")
                    if t.description:
                        print(f"    └─ {t.description}")

        elif choice == '3':
            # Update Task
            try:
                task_id = int(input("Enter Task ID to update: "))
                new_title = input("Enter new Title (Press Enter to keep old): ")
                new_desc = input("Enter new Description (Press Enter to keep old): ")
                
                if storage.update_task(task_id, new_title if new_title else None, new_desc if new_desc else None):
                    print("✅ Task Updated!")
                else:
                    print("❌ Task ID not found.")
            except ValueError:
                print("❌ Invalid ID! Please enter a number.")

        elif choice == '4':
            # Delete Task
            try:
                task_id = int(input("Enter Task ID to delete: "))
                if storage.delete_task(task_id):
                    print("✅ Task Deleted!")
                else:
                    print("❌ Task ID not found.")
            except ValueError:
                print("❌ Invalid ID! Please enter a number.")

        elif choice == '5':
            # Mark Complete
            try:
                task_id = int(input("Enter Task ID to toggle status: "))
                if storage.toggle_complete(task_id):
                    print("✅ Status Updated!")
                else:
                    print("❌ Task ID not found.")
            except ValueError:
                print("❌ Invalid ID! Please enter a number.")