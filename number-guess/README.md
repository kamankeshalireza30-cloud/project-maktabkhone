# 🎲 Number Guessing Game

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)
![Game](https://img.shields.io/badge/game-console-green)
![Difficulty](https://img.shields.io/badge/difficulty-beginner%2Fintermediate-yellow)

## 🎯 About The Game

An interactive console-based number guessing game where players try to guess a randomly generated number between 1 and 20. The game provides feedback after each guess and tracks statistics across multiple rounds.

## ✨ Features

### 🎮 Gameplay
- **Random Number Generation** - Each game has a unique secret number
- **10 Attempts Limit** - Challenge yourself to guess within attempts
- **Immediate Feedback** - "Higher" or "Lower" hints after each guess
- **Hint System** - Get a hint after 3 attempts
- **Attempt Tracking** - See remaining attempts

### 📊 Statistics
- **Games Played** - Total number of rounds
- **Win Rate** - Percentage of games won
- **Best Score** - Fewest attempts to win
- **Average Attempts** - Performance tracking
- **Games Lost** - Learn from failures

### 🎨 User Experience
- **Colorful Output** - Emojis for better visualization
- **Input Validation** - Prevents invalid entries
- **Clean Interface** - Well-formatted console output
- **Persistent Stats** - Statistics across multiple games

## 🚀 How to Play

1. **Run the game:**
   ```bash
   python number_guess.py

Follow the prompts:

Enter a number between 1 and 20

Receive feedback (Higher/Lower)

Keep guessing until you find the number

Try to beat your best score!

Sample Gameplay:
============================================================
🎲 NUMBER GUESSING GAME 🎲
============================================================

📋 RULES:
• I'm thinking of a number between 1 and 20
• You have 10 attempts to guess it
• After each guess, I'll tell you if it's higher or lower
• Try to guess in as few attempts as possible!
• You can ask for hints during the game
============================================================

🎯 Round #1
----------------------------------------

🔢 Guess #1: 10
📈 HIGHER than 10 | 9 attempt(s) remaining

🔢 Guess #2: 15
📉 LOWER than 15 | 8 attempt(s) remaining

💡 Need a hint? (y/n): y
💡 Hint: The number is even and above average.

🔢 Guess #3: 18
🎉 CORRECT! You guessed it in 3 attempt(s)!
🎖️  NEW RECORD! Best score!

🏗️ Code Structure 
number_guess/
│
├── number_guess.py           # Main game file
├── README.md                 # Documentation
└── requirements.txt          # Dependencies
Class Design
┌─────────────────────┐
│ NumberGuessingGame  │
├─────────────────────┤
│ - secret_number     │
│ - attempts          │
│ - max_attempts      │
│ - lower_bound       │
│ - upper_bound       │
├─────────────────────┤
│ + reset()           │
│ + validate_guess()  │
│ + make_guess()      │
│ + get_hint()        │
└─────────────────────┘
          │
          │ uses
          ▼
┌─────────────────────┐
│  GameStatistics     │
├─────────────────────┤
│ - games_played      │
│ - games_won         │
│ - total_attempts    │
│ - best_score        │
├─────────────────────┤
│ + update()          │
│ + get_win_rate()    │
│ + display()         │
└─────────────────────┘
📚 Concepts Demonstrated
Python Fundamentals
✅ Random module - Number generation

✅ Loops - Game and input loops

✅ Conditionals - Game logic

✅ Functions - Modular design

✅ Input validation - Error handling

Object-Oriented Programming
✅ Classes - Game and Statistics classes

✅ Encapsulation - Data hiding

✅ Type hints - Better documentation

✅ Methods - Behavior encapsulation

Advanced Features
✅ Tuple returns - Multiple return values

✅ Optional types - Null handling

✅ List comprehensions - Efficient code

✅ Exception handling - Robust input

🎓 Learning Outcomes
By playing/studying this game, you'll learn:

Game Logic Design - How to structure interactive games

User Input Handling - Validation and error recovery

Statistics Tracking - Data persistence across sessions

Clean Code Practices - Modular functions, type hints

Console Applications - Building CLI tools

🛠️ Requirements
# No external dependencies required!
# Uses only Python Standard Library:
# - random
# - typing
🚦 Difficulty Levels (Customizable)
You can modify the game difficulty by changing parameters:
# Easy Mode
game = NumberGuessingGame(lower_bound=1, upper_bound=10, max_attempts=15)

# Hard Mode  
game = NumberGuessingGame(lower_bound=1, upper_bound=50, max_attempts=7)

🤝 Contributing
Want to improve the game? Here are some ideas:

🔧 Add difficulty levels

📈 High score leaderboard

💾 Save statistics to file

🌐 GUI version with tkinter

🎵 Sound effects

📱 Web version with Flask

📞 Contact & Social
GitHub: https://github.com/kamankeshalireza30-cloud

Email: kamankeshalireza30@gmail.com

LinkedIn: www.linkedin.com/in/alireza-kamankesh

📝 License
This project is licensed under the MIT License - see the LICENSE file for details.

🌟 Show Your Support
If you enjoyed this game or found it helpful for learning:

⭐ Star this repository

🍴 Fork it to add features

📢 Share with friends

Happy Coding & Good Luck Guessing! 🎮✨