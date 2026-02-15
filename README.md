# 🐍 Python Practice Projects - Maktabkhooneh Course

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)
![Projects](https://img.shields.io/badge/projects-3-green)
![Status](https://img.shields.io/badge/status-completed-brightgreen)
![License](https://img.shields.io/badge/license-MIT-orange)

## 📌 Overview

This repository contains my practical projects and exercises from the **Maktabkhooneh Python programming course**. Each project demonstrates different concepts of Python programming, from basic to advanced levels, with a focus on clean code and best practices.

## 📚 Projects

| # | Project | Description | Key Concepts |
|---|---------|-------------|--------------|
| 1 | 🦁 **[Zoo Management System](./zoo-management/)** | Object-oriented zoo animal management | Classes, Inheritance, Magic Methods |
| 2 | 📝 **[To-Do List Manager](./todo-list/)** | Task management with file storage | CSV handling, CRUD operations |
| 3 | 🎲 **[Number Guessing Game](./number-guess/)** | Interactive guessing game with statistics | Game logic, Input validation |

---

## 🦁 Project 1: Zoo Management System

A comprehensive zoo management system demonstrating Object-Oriented Programming principles.

### ✨ Features
- **Base Animal Class** with common attributes (name, species, age, sound)
- **Bird Class** demonstrating inheritance with wing span attribute
- **Method Overriding** for specialized behavior
- **Magic Methods** (`__str__`, `__repr__`) for better object representation
- **Type Hints** and **Docstrings** for code documentation

### 🎯 Concepts Covered
- ✅ Classes and Objects
- ✅ Inheritance
- ✅ Method Overriding
- ✅ Class vs Instance Attributes
- ✅ Magic Methods
- ✅ Type Hints

[▶️ View Project](./zoo-management/) | [📖 Read Details](./zoo-management/README.md)

---

## 📝 Project 2: To-Do List Manager

A command-line task management application with persistent storage.

### ✨ Features
- **Add Tasks** with name, description, and priority
- **Remove Tasks** by selection
- **View All Tasks** with formatted output
- **Clear All Tasks** option
- **CSV File Storage** for data persistence
- **Input Validation** and error handling

### 🎯 Concepts Covered
- ✅ File I/O Operations
- ✅ CSV Module
- ✅ User Input Validation
- ✅ Error Handling (try-except)
- ✅ Menu-Driven Interface
- ✅ Data Persistence

[▶️ View Project](./todo-list/) | [📖 Read Details](./todo-list/README.md)

---

## 🎲 Project 3: Number Guessing Game

An interactive game where players guess a random number with statistics tracking.

### ✨ Features
- **Random Number Generation** (1-20 range)
- **10 Attempts Limit** per game
- **Immediate Feedback** (Higher/Lower hints)
- **Hint System** after 3 attempts
- **Statistics Tracking** across multiple games
- **Win Rate** and **Best Score** tracking

### 🎯 Concepts Covered
- ✅ Random Module
- ✅ Loops and Conditionals
- ✅ Input Validation
- ✅ Statistics Calculation
- ✅ Game Loop Design
- ✅ User Experience Design

[▶️ View Project](./number-guess/) | [📖 Read Details](./number-guess/README.md)

---

## 🏗️ Repository Structure
python-maktabkhooneh/
│
├── README.md # Main README (you are here)
├── .gitignore # Git ignore file
│
├── zoo-management/ # Project 1: Zoo System
│ ├── README.md # Project documentation
│ ├── animal_zoo.py # Main code
│ └── examples/ # (optional) Example usage
│
├── todo-list/ # Project 2: To-Do List
│ ├── README.md # Project documentation
│ ├── todo_list.py # Main code
│ └── tasks.csv # Auto-generated data file
│
└── number-guess/ # Project 3: Guessing Game
├── README.md # Project documentation
└── number_guess.py # Main code

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher
- No external libraries required!

### Clone and Run

```bash
# Clone the repository
git clone https://github.com/kamankeshalireza30-cloud/python-maktabkhooneh.git

# Navigate to project directory
cd python-maktabkhooneh

# Run any project
python zoo-management/animal_zoo.py
python todo-list/todo_list.py
python number-guess/number_guess.py
💻 Sample Outputs
Zoo Management System
🌟 Welcome to Python Zoo Management System 🌟

🦁 Lion Information:
==============================
🏛 Zoo: Python Zoo
🦁 Name: Simba
🔬 Species: Lion
📅 Age: 5 years
==============================
Simba says: Roar
To-Do List Manager
📚 TO-DO LIST MANAGER
==================================================
1. ➕ Add Task
2. ❌ Remove Task
3. 📋 Show Tasks
4. 🗑️ Clear All Tasks
5. 🚪 Exit
==================================================
Number Guessing Game
🎯 Round #1
----------------------------------------
🔢 Guess #1: 10
📈 HIGHER than 10 | 9 attempt(s) remaining
🔢 Guess #2: 15
🎉 CORRECT! You guessed it in 2 attempt(s)!
📊 Skills Demonstrated
Python Fundamentals
✅ Variables & Data Types

✅ Control Flow (if/else, loops)

✅ Functions & Modules

✅ File Handling

✅ Exception Handling

Object-Oriented Programming
✅ Classes & Objects

✅ Inheritance

✅ Polymorphism

✅ Encapsulation

✅ Magic Methods

Best Practices
✅ Type Hints

✅ Docstrings

✅ Clean Code

✅ Input Validation

✅ Error Handling

✅ Code Organization

🎓 Learning Journey
This repository represents my progress through the Maktabkhooneh Python course:

Basics → Number Guessing Game (fundamentals)

Intermediate → To-Do List (file handling, user input)

Advanced → Zoo Management (OOP concepts)

🤝 Contributing
Found a bug or want to improve something? Contributions are welcome!

Fork the repository

Create your feature branch (git checkout -b feature/improvement)

Commit changes (git commit -m 'Add improvement')

Push to branch (git push origin feature/improvement)

Open a Pull Request

📞 Contact
GitHub: https://github.com/kamankeshalireza30-cloud

Email: kamankeshalireza30@gmail.com

LinkedIn: www.linkedin.com/in/alireza-kamankesh

📝 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments
Maktabkhooneh for the comprehensive Python course

Python community for excellent documentation

Everyone who finds these projects useful!

⭐ Support
If you find these projects helpful for learning Python:

⭐ Star this repository

🍴 Fork it to add your own features

📢 Share with fellow learners

💬 Open issues for suggestions

🚀 Happy Coding! Keep Learning, Keep Growing!

https://img.shields.io/badge/Made%2520with-Python-1f425f.svg
https://img.shields.io/badge/Maintained%253F-yes-green.svg