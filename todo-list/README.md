# 📝 To-Do List Manager

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)
![File Storage](https://img.shields.io/badge/storage-CSV-green)
![OOP](https://img.shields.io/badge/OOP-Classes-brightgreen)

## 📋 Project Description

A command-line To-Do List application built with Python that demonstrates Object-Oriented Programming principles and file handling. Tasks are stored persistently in a CSV file.

## ✨ Features

- ✅ **Add Tasks** - Create new tasks with name, description, and priority
- ✅ **Remove Tasks** - Delete tasks by selecting their number
- ✅ **View Tasks** - Display all tasks with beautiful formatting
- ✅ **Clear All** - Remove all tasks at once
- ✅ **Persistent Storage** - Tasks are saved to CSV file
- ✅ **Error Handling** - Robust input validation and error management

## 🎯 OOP Concepts Demonstrated

- **Classes & Objects** - Task and ToDoList classes
- **Encapsulation** - Data and methods bundled together
- **Type Hints** - Better code documentation
- **Magic Methods** - `__str__` and `__repr__` implementations
- **File I/O** - Reading/writing CSV files

## 📊 Class Structure
┌─────────────────┐
│ Task │
├─────────────────┤
│ name │
│ description │
│ priority │
├─────────────────┤
│ to_list() │
│ str() │
│ repr() │
└─────────────────┘

┌─────────────────┐
│ ToDoList │
├─────────────────┤
│ filename │
│ tasks[] │
├─────────────────┤
│ add_task() │
│ remove_task() │
│ show_tasks() │
│ save_to_file() │
│ load_from_file()│
│ clear_all_tasks()│
└─────────────────┘

## 🚀 How to Run

```bash
# Clone the repository
git clone https://github.com/username/todo-list-manager.git

# Navigate to project directory
cd todo-list-manager

# Run the application
python todo_list.py
💻 Sample Usage
🌟 Welcome to To-Do List Manager! 🌟

==================================================
📚 TO-DO LIST MANAGER
==================================================
1. ➕ Add Task
2. ❌ Remove Task
3. 📋 Show Tasks
4. 🗑️ Clear All Tasks
5. 🚪 Exit
==================================================
👉 Choose an option (1-5): 1

➕ ADD NEW TASK
------------------------------
Task name: Buy groceries
Description: Milk, eggs, bread
Priority (High/Medium/Low): High
✅ Task 'Buy groceries' added successfully.
📁 File Structure
todo-list-manager/
│
├── todo_list.py          # Main application file
├── tasks.csv             # Task storage (auto-generated)
├── README.md             # Documentation
└── requirements.txt      # Dependencies (empty for this project)
🛠️ Requirements
Python 3.6 or higher

No external packages required (uses only standard library)

📝 Task Priority Levels
🔴 High - Urgent tasks

🟡 Medium - Normal priority

🟢 Low - Can be done later

🎓 Learning Outcomes
By studying this code, you'll learn:

OOP Fundamentals - Class design and object interaction

File Handling - Reading/writing CSV files

User Input Validation - Robust error handling

Clean Code Practices - Type hints, docstrings, proper naming

Menu-Driven Programs - Interactive console applications

🤝 Contributing
Feel free to fork this project and add new features:

Add task categories

Implement due dates

Add search functionality

Create task sorting options

Add data export features

📞 Contact
GitHub: https://github.com/kamankeshalireza30-cloud

Email: kamankeshalireza30@gmail.com

LinkedIn: www.linkedin.com/in/alireza-kamankesh

⭐️ If you find this project helpful, please give it a star! ⭐️
