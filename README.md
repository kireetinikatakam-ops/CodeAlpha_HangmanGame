# CodeAlpha Hangman Game

## About the Project
This is a simple console-based Hangman Game developed using Python as part of my CodeAlpha internship.

The game randomly selects a word from a category, and the player must guess the hidden word one letter at a time.

## Features
- Random category selection
- Random word selection
- Four categories: Technology, Animals, Fruits, and Countries
- Maximum of 6 incorrect guesses
- Letter validation
- Prevention of repeated guesses
- Win and lose messages

## Technologies Used
- Python 3
- Random module

## How to Play
1. Run the Python program.
2. A random category will be displayed.
3. Guess the hidden word by entering one letter at a time.
4. Correct guesses reveal the letter.
5. Incorrect guesses increase the wrong guess count.
6. You have a maximum of 6 incorrect guesses.
7. Guess the complete word to win!

## Sample Output

```text
================================
       HANGMAN GAME
================================
Category: fruits

Word: _ _ _ _ _
Wrong guesses: 0 / 6

Guess a letter: M
Correct guess!

Word: M _ _ _ _
Wrong guesses: 0 / 6
```

## Requirements
- Python 3.x
- No external libraries required.

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Run the following command:

```bash
python hangman.py
```

## Project Structure

```text
CodeAlpha_HangmanGame/
│
├── hangman.py
├── README.md
└── LICENSE
```

## Internship
Developed as part of the CodeAlpha Python Programming Internship.
