# 2048 Game

Welcome to the **2048 Game**, a Python implementation of the classic sliding tile puzzle game. Players combine numbered tiles on a 4x4 grid to reach the coveted 2048 tile. This project offers three interfaces: a Tkinter GUI, a modern CustomTkinter GUI, and a command-line version.

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [How to Play](#how-to-play)
- [File Structure](#file-structure)
- [Running the Game](#running-the-game)
- [Game Mechanics](#game-mechanics)
- [Contributing](#contributing)
- [License](#license)

## Overview
The 2048 game challenges players to slide tiles on a 4x4 grid, merging tiles with the same value to double their number. The goal is to create a tile with the value 2048 while keeping the grid playable. This project provides two GUI versions (using Tkinter and CustomTkinter) and a command-line interface, each leveraging shared game logic.

## Features
- **Multiple Interfaces**:
  - Tkinter GUI with a classic, minimalistic design.
  - CustomTkinter GUI with a modern, dark-themed aesthetic.
  - Command-line interface for text-based gameplay.
- **Gameplay**:
  - Smooth tile movement using arrow keys or WASD.
  - Visual feedback with distinct tile colors for each value.
  - Score tracking with current and best score display.
  - Win detection (reaching 2048) and game-over detection.
  - "New Game" button to restart easily in GUI versions.
- **Responsive Design**:
  - Dynamic font sizing for larger tile values.
  - Consistent and intuitive user experience across interfaces.

## Prerequisites
- **Python**: Version 3.6 or higher.
- **Tkinter**: Included with Python's standard library.
- **CustomTkinter**: Required for the modern GUI version.

## Installation
1. **Clone the Repository**:
   ```bash
   git clone <repository-url>
   cd 2048-game
   ```
2. **Install CustomTkinter**:
   ```bash
   pip install customtkinter
   ```
3. **Verify Python Installation**:
   ```bash
   python --version
   ```
   Ensure Tkinter is available (it comes with standard Python installations).

## How to Play
- **Objective**: Merge tiles with the same value to create a 2048 tile.
- **Controls**:
  - Use **arrow keys** or **WASD** to slide tiles up, down, left, or right.
  - Tiles merge when two with the same value collide, doubling the value.
- **Game States**:
  - **Win**: A 2048 tile is created (GUI versions display a congratulatory message).
  - **Lose**: No moves are possible (no empty cells or adjacent matching tiles).
  - **New Game**: Click the "New Game" button in GUI versions or restart the script for the command-line version.
- **Scoring**: Each merge adds the new tile's value to the score. The best score is tracked across sessions.

## File Structure
```
2048-game/
├── game_gui_tk.py      # Tkinter-based GUI implementation
├── game_tk.py         # CustomTkinter-based GUI implementation
├── main.py            # Core game logic and command-line interface
└── README.md          # Project documentation
```

## Running the Game
Choose your preferred interface and run the corresponding script:

1. **Tkinter GUI**:
   ```bash
   python game_gui_tk.py
   ```
   A classic, lightweight interface with a beige theme.

2. **CustomTkinter GUI**:
   ```bash
   python game_tk.py
   ```
   A modern, dark-themed interface with rounded tiles.

3. **Command-Line Interface**:
   ```bash
   python main.py
   ```
   Note: The command-line version requires manual input of `w`, `a`, `s`, or `d` and may need additional code for a complete interactive loop.

## Game Mechanics
The core logic, implemented in `main.py` and reused in both GUI versions, includes:
- **Initialization**: Creates a 4x4 grid with two random tiles (2 or 4, with 90% and 10% probability, respectively).
- **Tile Addition**: Adds a new tile (2 or 4) to a random empty cell after each valid move.
- **Movement**:
  - `move_left`, `move_right`, `move_up`, `move_down`: Slide and merge tiles in the specified direction.
  - Helper functions: `compress` (shifts tiles), `merge` (combines equal tiles), `reverse` (flips rows), `transpose` (swaps rows/columns).
- **Game State**:
  - Checks for a win (2048 tile), loss (no valid moves), or ongoing game.
  - GUI versions display pop-up messages for win/loss conditions.

The GUI implementations enhance the experience with visual tiles, color-coded by value, and real-time score updates.

## Contributing
Contributions are welcome! To contribute:
1. Fork the repository.
2. Create a new branch (`git checkout -b feature/your-feature`).
3. Make your changes and commit (`git commit -m "Add your feature"`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a pull request with a clear description of your changes.

Please ensure your code follows the existing style and includes appropriate comments.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.