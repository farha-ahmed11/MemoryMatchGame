
# 🧠 Memory Match Game

A desktop-based Memory Match Game developed using **Python** and **Tkinter**. The game challenges players to find matching pairs of cards by remembering their positions.

The project follows **Object-Oriented Programming (OOP)** principles and is organized into separate modules for game logic, graphical user interface, and data management.

---

## 📸 Screenshots

### Main Menu
![Main Menu](docs/images/main_menu.png)

### Difficulty Selection
![Difficulty Selection](docs/images/difficulty.png)

### Gameplay

![Gameplay - First Screenshot](docs/images/gameplay.png)

![Gameplay - Second Screenshot](docs/images/gameplay2.png)

### Result Screen
![Result Screen](docs/images/result.png)

### Leaderboard
![Leaderboard](docs/images/leaderboard.png)

---

## ✨ Features

- Player name entry.
- Three difficulty levels: Easy, Medium, and Hard.
- Random card shuffling.
- Interactive card matching gameplay.
- Attempts tracking.
- Matched pairs tracking.
- Remaining pairs tracking.
- Game timer.
- Dynamic score calculation.
- Results screen displaying game statistics.
- Leaderboard for player scores.
- Persistent leaderboard data using JSON.
- Play Again and Back to Main Menu options.
- Input validation and error handling.

---

## 🎯 Difficulty Levels

| Difficulty | Number of Pairs | Number of Cards |
|---|---:|---:|
| Easy | 6 | 12 |
| Medium | 8 | 16 |
| Hard | 12 | 24 |

---

## 🏆 Scoring System

The score depends on the selected difficulty, successful matches, mismatches, and elapsed time.

### Match Rewards

| Difficulty | Points per Match |
|---|---:|
| Easy | +100 |
| Medium | +200 |
| Hard | +300 |

### Mismatch Penalty

- 10 points are deducted for each mismatch.
- The score cannot become negative.

### Time Penalty

- 1 point is deducted for every elapsed second.
- Time deductions are applied while the score is above zero.

### Example

For an Easy game:

- Two successful matches: +200 points.
- One mismatch: -10 points.
- Five elapsed seconds: -5 points.

**Final Score = 200 - 10 - 5 = 185 points.**

---

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **Tkinter** – Graphical User Interface.
- **JSON** – Saving and loading leaderboard data.
- **Pytest** – Automated testing.

---

## 📁 Project Structure

```text
MemoryMatchGame/
│
├── data/
│
├── game/
│   ├── card.py
│   ├── game.py
│   ├── game_result.py
│   └── player.py
│
├── gui/
│   ├── game_gui.py
│   ├── gameplay_screen.py
│   ├── leaderboard_screen.py
│   ├── menu_screen.py
│   └── result_screen.py
│
├── managers/
│   ├── leaderboard_manager.py
│   └── score_manager.py
│
├── tests/
│   ├── test_card.py
│   ├── test_game.py
│   ├── test_game_result.py
│   ├── test_leaderboard.py
│   ├── test_player.py
│   └── test_score.py
│
├── docs/
│   ├── images/
│   ├── diagrams/
│   └── AI Usage Log.docx
│
├── main.py
├── game_flow_demo.py
├── requirements.txt
└── README.md
```

---

## 🏗️ Design Overview

The project is organized into separate modules to improve code readability, maintainability, and reusability.

- **game:** Contains the core game logic and game-related classes.
- **gui:** Contains the graphical screens and handles user interaction.
- **managers:** Handles score calculation and leaderboard data management.
- **tests:** Contains automated tests for the project components.
- **data:** Stores local game data.

UML diagrams, flowcharts, and detailed design explanations are included in the `docs/diagrams/` directory.

### Class Diagram

![Class Diagram](docs/diagrams/uml_class_diagram.png)

### Use Case Diagram

![Use Case Diagram](docs/diagrams/use_case_diagram.png)

### Game Flowchart

![Game Flowchart](docs/diagrams/flowchart.png)

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.x
- pip

Tkinter is included with most standard Python installations.

### 1. Clone the Repository

```bash
git clone https://github.com/farha-ahmed11/MemoryMatchGame.git
```

### 2. Navigate to the Project Directory

```bash
cd MemoryMatchGame
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Game

```bash
python main.py
```

---

## 🧪 Running Tests

The project uses Pytest for automated testing.

To run all tests, execute:

```bash
python -m pytest -v
```

---

## 🤖 AI Usage

AI tools were used as supporting resources during development for:

- Understanding programming concepts and Object-Oriented Programming principles.
- Exploring implementation approaches.
- Debugging and troubleshooting errors.
- Reviewing possible code improvements.
- Assisting with project documentation.

AI-generated suggestions were reviewed, adapted where appropriate, and tested during development.

For more details, see the [AI Usage Log](docs/AI%20Usage%20Log.docx), which documents the AI assistance used throughout the development process.

---

## 👩‍💻 Author

Developed as a Python project using Object-Oriented Programming principles.
