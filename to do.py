"""
📝 To-Do List Manager
A simple task management application with CSV file storage.
Demonstrates OOP principles, file handling, and user interaction.
"""

import csv
import os
from typing import List, Optional


class Task:
    """
    Represents a single task with its properties.
    
    Attributes:
        name (str): Task title/name
        description (str): Detailed task description
        priority (str): Task priority (High/Medium/Low)
    """

    def __init__(self, name: str, description: str, priority: str):
        """
        Initialize a new task.
        
        Args:
            name: Task title
            description: Task description
            priority: Task priority level
        """
        self.name = name
        self.description = description
        self.priority = priority

    def to_list(self) -> List[str]:
        """
        Convert task object to list format for CSV storage.
        
        Returns:
            List[str]: Task attributes as a list
        """
        return [self.name, self.description, self.priority]

    def __str__(self) -> str:
        """String representation of the task."""
        return f"📌 {self.name} | {self.description} | Priority: {self.priority}"

    def __repr__(self) -> str:
        """Official representation for debugging."""
        return f"Task(name='{self.name}', priority='{self.priority}')"


class ToDoList:
    """
    Manages a collection of tasks with file persistence.
    
    Attributes:
        filename (str): CSV file name for data storage
        tasks (List[Task]): List of task objects
    """

    def __init__(self, filename: str = "tasks.csv"):
        """
        Initialize the to-do list and load existing tasks.
        
        Args:
            filename: Name of the CSV file for data storage
        """
        self.filename = filename
        self.tasks: List[Task] = []
        self.load_from_file()

    def add_task(self, task: Task) -> None:
        """
        Add a new task to the list and save to file.
        
        Args:
            task: Task object to add
        """
        self.tasks.append(task)
        self.save_to_file()
        print(f"✅ Task '{task.name}' added successfully.")

    def remove_task(self, index: int) -> None:
        """
        Remove a task by its index and save to file.
        
        Args:
            index: Index of the task to remove (0-based)
        """
        if 0 <= index < len(self.tasks):
            removed_task = self.tasks.pop(index)
            self.save_to_file()
            print(f"✅ Task '{removed_task.name}' removed successfully.")
        else:
            print("❌ Invalid task number. Please try again.")

    def show_tasks(self) -> None:
        """Display all tasks with their index numbers."""
        if not self.tasks:
            print("📭 No tasks found. Your to-do list is empty.")
            return

        print("\n" + "=" * 50)
        print("📋 Your Tasks:")
        print("=" * 50)
        
        for i, task in enumerate(self.tasks, 1):
            priority_emoji = {
                "High": "🔴",
                "Medium": "🟡", 
                "Low": "🟢"
            }.get(task.priority, "⚪")
            
            print(f"{i}. {priority_emoji} {task.name}")
            print(f"   📝 {task.description}")
            print(f"   ⚡ Priority: {task.priority}")
            print("-" * 40)

    def save_to_file(self) -> None:
        """Save all tasks to CSV file."""
        try:
            with open(self.filename, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                for task in self.tasks:
                    writer.writerow(task.to_list())
        except IOError as e:
            print(f"❌ Error saving to file: {e}")

    def load_from_file(self) -> None:
        """Load tasks from CSV file if it exists."""
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, mode="r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file)
                for row in reader:
                    if len(row) == 3:  # Validate data format
                        self.tasks.append(Task(row[0], row[1], row[2]))
        except (IOError, csv.Error) as e:
            print(f"❌ Error loading from file: {e}")

    def get_task_count(self) -> int:
        """Return the number of tasks."""
        return len(self.tasks)

    def clear_all_tasks(self) -> None:
        """Remove all tasks from the list."""
        self.tasks.clear()
        self.save_to_file()
        print("🗑️ All tasks cleared successfully.")


def display_menu() -> None:
    """Display the main menu options."""
    print("\n" + "=" * 50)
    print("📚 TO-DO LIST MANAGER")
    print("=" * 50)
    print("1. ➕ Add Task")
    print("2. ❌ Remove Task")
    print("3. 📋 Show Tasks")
    print("4. 🗑️ Clear All Tasks")
    print("5. 🚪 Exit")
    print("=" * 50)


def get_user_choice() -> str:
    """
    Get and validate user menu choice.
    
    Returns:
        str: User's menu choice
    """
    return input("👉 Choose an option (1-5): ").strip()


def add_task_interactive(todo_list: ToDoList) -> None:
    """
    Interactive function to add a new task.
    
    Args:
        todo_list: ToDoList instance
    """
    print("\n➕ ADD NEW TASK")
    print("-" * 30)
    
    name = input("Task name: ").strip()
    if not name:
        print("❌ Task name cannot be empty.")
        return

    description = input("Description: ").strip()
    
    # Validate priority input
    while True:
        priority = input("Priority (High/Medium/Low): ").strip().capitalize()
        if priority in ["High", "Medium", "Low"]:
            break
        print("❌ Please enter High, Medium, or Low.")

    task = Task(name, description, priority)
    todo_list.add_task(task)


def remove_task_interactive(todo_list: ToDoList) -> None:
    """
    Interactive function to remove a task.
    
    Args:
        todo_list: ToDoList instance
    """
    if not todo_list.tasks:
        print("📭 No tasks to remove.")
        return

    todo_list.show_tasks()
    
    try:
        task_num = int(input("\n🔢 Enter task number to remove: "))
        index = task_num - 1  # Convert to 0-based index
        todo_list.remove_task(index)
    except ValueError:
        print("❌ Please enter a valid number.")
    except KeyboardInterrupt:
        print("\n⏹️ Operation cancelled.")


def main():
    """Main program loop."""
    todo_list = ToDoList()
    
    print("🌟 Welcome to To-Do List Manager! 🌟")
    
    while True:
        try:
            display_menu()
            choice = get_user_choice()

            if choice == "1":
                add_task_interactive(todo_list)

            elif choice == "2":
                remove_task_interactive(todo_list)

            elif choice == "3":
                todo_list.show_tasks()

            elif choice == "4":
                if todo_list.tasks:
                    confirm = input("⚠️ Are you sure you want to clear all tasks? (y/n): ").lower()
                    if confirm == 'y':
                        todo_list.clear_all_tasks()
                else:
                    print("📭 No tasks to clear.")

            elif choice == "5":
                print("\n👋 Goodbye! Have a productive day!")
                print(f"📊 Total tasks managed: {todo_list.get_task_count()}")
                break

            else:
                print("❌ Invalid option. Please choose 1-5.")

        except KeyboardInterrupt:
            print("\n\n👋 Program terminated by user. Goodbye!")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()