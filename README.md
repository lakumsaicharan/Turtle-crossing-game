# 🐢 Turtle Crossing Game

A Python implementation of the classic Frogger-style arcade game using the Turtle graphics library. Guide your turtle safely across a busy road filled with fast-moving cars!

## 📋 Description

This is an interactive arcade-style game where players control a turtle attempting to cross a multi-lane highway. The objective is to safely navigate through increasingly faster traffic to reach the other side. Each successful crossing increases the difficulty by speeding up the cars, testing your reflexes and timing skills.

## ✨ Features

- 🎮 **Simple Controls**: Use the 'Up' arrow key to move your turtle forward
- 🚗 **Dynamic Traffic**: Randomly generated cars moving at varying speeds
- 📈 **Progressive Difficulty**: Car speed increases with each successful crossing
- 🏆 **Score Tracking**: Level counter displays your current progress
- 💥 **Collision Detection**: Game over when turtle collides with any car
- 🎨 **Colorful Graphics**: Bright, randomly colored cars for visual appeal

## 🎯 Game Mechanics

- **Player**: Turtle starts at the bottom of the screen
- **Objective**: Reach the top of the screen without being hit
- **Cars**: Move from right to left at increasing speeds
- **Levels**: Each successful crossing increments the level and increases car speed
- **Game Over**: Triggered when the turtle collides with a car

## 🛠️ Technologies Used

- **Python 3.x**
- **Turtle Graphics Module**: Built-in Python library for creating graphics
- **Object-Oriented Programming**: Modular code structure with separate classes

## 📁 Project Structure

```
Turtle-crossing-game/
│
├── main.py              # Main game loop and logic
├── player.py            # Player (turtle) class and movement
├── car_manager.py       # Car generation and movement logic
├── scoreboard.py        # Level tracking and display
├── LICENSE              # MIT License
└── README.md            # Project documentation
```

## 🚀 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/lakumsaicharan/Turtle-crossing-game.git
   cd Turtle-crossing-game
   ```

2. **Ensure Python is installed**:
   ```bash
   python --version
   ```
   *Note: Python 3.x is required*

3. **Run the game**:
   ```bash
   python main.py
   ```

## 🎮 How to Play

1. **Start the Game**: Run `main.py` to launch the game window
2. **Move the Turtle**: Press the **Up Arrow** key to move forward
3. **Avoid Cars**: Navigate through traffic without colliding
4. **Reach the Top**: Successfully cross to advance to the next level
5. **Increase Difficulty**: Each level makes the cars faster
6. **Game Over**: Hit by a car? Try again to beat your high score!

## 🎓 Learning Objectives

This project demonstrates:
- ✅ Object-Oriented Programming (OOP) principles
- ✅ Game loop implementation
- ✅ Event handling and user input
- ✅ Collision detection algorithms
- ✅ Modular code organization
- ✅ Python Turtle graphics library usage

## 🤝 Contributing

Contributions are welcome! Feel free to:
- 🐛 Report bugs
- 💡 Suggest new features
- 🔧 Submit pull requests

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Lakum Sai Charan**
- GitHub: [@lakumsaicharan](https://github.com/lakumsaicharan)
- Part of the 100 Days of Code Challenge

## 🙏 Acknowledgments

- Inspired by the classic Frogger arcade game
- Built as part of Python learning journey
- Thanks to the Python Turtle graphics community

---

⭐ **Enjoyed the game? Give it a star!** ⭐
