# 🎮 Number Guessing Game — Flet GUI

<p align="center">
  <strong>A modern, interactive number guessing game built with Python and Flet.</strong>
  <br>
  Guess the secret number, challenge yourself with different difficulty levels, and test your intuition!
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/GUI-Flet-7C3AED" alt="Flet">
  <img src="https://img.shields.io/badge/Platform-Desktop%20%7C%20Web%20%7C%20Mobile-06B6D4" alt="Platforms">
  <img src="https://img.shields.io/badge/Project-Personal%20Portfolio-EC4899" alt="Portfolio Project">
</p>

---

## 📸 Screenshots

<p align="center">
  <img src="src/assets/home.png" width="800" alt="Number Guessing Game Main Menu">
  <br>
  <em>Main Menu</em>
</p>

<p align="center">
  <img src="src/assets/gameplay.png" width="800" alt="Number Guessing Game Gameplay">
  <br>
  <em>Gameplay Screen</em>
</p>

---

## ✨ About The Project

**Number Guessing Game** is a graphical version of a classic number guessing game, developed using Python and the [Flet](https://flet.dev/) framework.

Instead of a traditional command-line interface, this project provides a visual gaming experience with dedicated screens, interactive controls, difficulty selection, and a gameplay interface designed to make the experience more engaging.

The player selects a difficulty level and tries to find a randomly generated secret number within a limited number of attempts.

The project focuses not only on implementing the game mechanics, but also on creating a modern GUI, organizing the code, and exploring how Python can be used to build interactive desktop and cross-platform applications.

## 🚀 Features

- 🎨 **Modern Graphical Interface** — A game-inspired UI with a dark background and vibrant neon accents.
- 🏠 **Main Menu** — A dedicated home screen for navigating the game.
- 🎯 **Difficulty Selection** — Choose a challenge level before starting a game.
- 🎮 **Interactive Gameplay** — Play through a dedicated game screen instead of using terminal input.
- 🔢 **Numeric Keypad** — Enter guesses through an on-screen number keypad.
- ⬆️⬇️ **Guess Feedback** — Get feedback to understand whether your guess is higher or lower than the secret number.
- 📜 **Guess History** — Review previous guesses and their results during the game.
- ⏳ **Attempt Tracking** — Keep track of your remaining attempts as you play.
- 🏆 **Game Result Screen** — View the final outcome, including victory, defeat, or quitting the game.
- 📊 **Game Statistics** — Review important gameplay information on the result screen.
- 🔄 **Replay Experience** — Return to the game flow and start another challenge.
- 🧩 **Reusable UI Components** — Build the interface from smaller components rather than repeating UI code.
- 🛠️ **Python + Flet** — Create a graphical application using Python and Flet.

## 🖥️ Screens

The game is organized into multiple screens to create a complete gameplay flow:

| Screen     | Description                                      |
| ---------- | ------------------------------------------------ |
| Home       | Main menu and game navigation                    |
| Difficulty | Select the challenge level                       |
| Gameplay   | Enter guesses, track attempts, and view feedback |
| Result     | View the game outcome and gameplay statistics    |

## 🎨 UI & Design

The interface follows a modern arcade-inspired visual style.

- Dark surfaces with neon-inspired accent colors
- Purple, cyan, and pink color palette
- Card-based layouts
- Clear visual hierarchy
- Interactive buttons and gameplay controls
- Dedicated screens for different stages of the game

The goal is to make a simple classic game feel more like a small desktop game rather than a basic programming exercise.

## 🧠 What This Project Demonstrates

This project explores several practical software development concepts:

- Building a graphical application with Python
- Working with the Flet UI framework
- Creating reusable interface components
- Managing game state and user interaction
- Separating interface code from game behavior
- Organizing a project into a maintainable structure
- Designing navigation between multiple screens
- Handling gameplay feedback and result states
- Preparing a Python application for different platforms

## 🏗️ Project Structure

```text
number-guessing-game-gui/
│
├── src/                  # Application source code
│
├── tests/                # Project tests
│
├── assets/               # Screenshots and project assets
│   ├── home.png
│   └── gameplay.png
│
├── pyproject.toml        # Project configuration and dependencies
│
├── README.md             # Project documentation
│
└── .gitignore            # Git ignored files
```

## 🛠️ Technologies

| Technology         | Purpose                                  |
| ------------------ | ---------------------------------------- |
| Python             | Main programming language                |
| Flet               | Graphical user interface                 |
| Flutter            | UI rendering foundation used by Flet     |
| uv                 | Python project and dependency management |
| pytest / Flet Test | Testing infrastructure                   |

## 📋 Requirements

Before running the project, make sure you have:

- Python 3.10 or later
- [uv](https://docs.astral.sh/uv/) installed
- Git (recommended)
- A terminal or code editor such as VS Code

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/MehdiDamerchi/number-guessing-game-gui.git
```

### 2. Navigate to the project directory

```bash
cd number-guessing-game-gui
```

### 3. Install project dependencies

```bash
uv sync
```

This command creates or updates the project environment and installs the required dependencies.

## ▶️ Run the App

### Desktop Application

```bash
uv run flet run
```

### Web Application

```bash
uv run flet run --web
```

For additional details, check the [Flet Getting Started Guide](https://flet.dev/docs/getting-started/).

## 📦 Build the App

Flet supports packaging applications for multiple platforms.

### Android

```bash
flet build apk -v
```

### iOS

```bash
flet build ipa -v
```

### Windows

```bash
flet build windows -v
```

### macOS

```bash
flet build macos -v
```

### Linux

```bash
flet build linux -v
```

### Web

```bash
flet build web -v
```

For platform-specific setup, dependencies, and signing requirements, refer to the official [Flet Packaging Guides](https://flet.dev/docs/publish/).

> Note: Building for a specific platform may require additional platform tools and configuration.

## 💡 Why This Project?

This project was built to go beyond a simple command-line game.

It combines basic game mechanics with graphical interface development, user interaction, navigation, and application structure.

It is a practical example of turning a small Python idea into a more complete and visually engaging application.

## 👨‍💻 Author

**Mehdi Damerchi**

Computer Science Student | Python Developer

- GitHub: [@MehdiDamerchi](https://github.com/MehdiDamerchi)

---

<p align="center">
  Made with Python and Flet 💜
</p>
