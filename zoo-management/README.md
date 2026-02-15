# 🦁 Python Zoo Management System

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)
![OOP](https://img.shields.io/badge/OOP-Inheritance-green)
![Status](https://img.shields.io/badge/status-complete-brightgreen)

## 📝 Project Description

A simple zoo management system using **Object-Oriented Programming (OOP)** concepts in Python. This project includes base classes for managing animals and demonstrates inheritance in Python.

## 🎯 Implemented Concepts

- ✅ Classes and Objects in Python
- ✅ Class Attributes
- ✅ Constructor - `__init__`
- ✅ Instance Methods
- ✅ Inheritance
- ✅ Method Overriding
- ✅ Magic Methods - `__str__` and `__repr__`
- ✅ Type Hints

## 📊 Class Structure
┌─────────────┐
│ Animal │
├─────────────┤
│ zoo_name │
│ name │
│ species │
│ age │
│ sound │
├─────────────┤
│ make_sound()│
│ info() │
└─────────────┘
▲
│
┌─────────────┐
│ Bird │
├─────────────┤
│ wing_span │
├─────────────┤
│ make_sound()│
│ info() │
│ fly() │
└─────────────┘

## 🚀 How to Run

```bash
# Run directly
python animal_zoo.py

# Or in Python interactive environment
>>> from animal_zoo import Animal, Bird
>>> lion = Animal("Simba", "Lion", 5, "Roar")
>>> lion.info()

💻 Sample Output
🌟 Welcome to Python Zoo Management System 🌟
==================================================

🦁 Lion Information:
==============================
🏛 Zoo: Python Zoo
🦁 Name: Simba
🔬 Species: Lion
📅 Age: 5 years
==============================
Simba says: Roar

📝 Summary: 🐾 Simba | Lion | 5 yrs | Sound: Roar
📋 Prerequisites
Python 3.6 or higher

No external libraries required!

🛠 How to Use the Classes
Create a regular animal:
lion = Animal("Simba", "Lion", 5, "Roar")
lion.info()
lion.make_sound()
Create a bird:
parrot = Bird("Rio", "Macaw", 2, "Squawk", 25)
parrot.info()
parrot.fly()
📝 Educational Notes
super() is used to call parent class methods

Type hints added for better code readability

Docstrings for comprehensive documentation

Emojis used for better visual output

🎓 What You'll Learn
Basic OOP concepts in Python

How to define classes and create objects

Inheritance and Polymorphism

Magic methods and their usage

Clean and professional coding practices

📞 Contact Me
GitHub: https://github.com/kamankeshalireza30-cloud

Email: kamankeshalireza30@gmail.com

LinkedIn: www.linkedin.com/in/alireza-kamankesh

⭐️ If you found this project helpful for learning OOP, please star it! ⭐️