# Hangman Game

This is my Hangman game project, made as part of my Python internship task at CodeAlpha.

## About the project

It's a basic command-line Hangman game. The computer picks a random word from a list of 5 words, and the player has to guess it letter by letter. You get 6 wrong guesses before you lose. Nothing fancy, just plain text input/output in the terminal.

## What it can do

- Picks a random word every time you play (from a list of 5)
- Keeps track of wrong guesses, max 6 allowed
- Tells you if the letter you guessed is right or wrong
- Won't let you guess the same letter twice
- Shows the word progress using underscores, like `_ _ t h _ n`
- Asks if you want to play again after the game ends

## Concepts I used

Since this task was meant to practice a few core Python basics, here's where each one shows up in my code:

- **random** – used to pick a random word from the list at the start
- **while loop** – runs the game repeatedly until you win or run out of guesses
- **if-else** – checks things like whether the guess is correct, repeated, or invalid
- **strings** – the word itself and the underscore display are both strings
- **lists** – one list holds the 5 words, another keeps track of letters already guessed

## How to run it

1. Install Python 3 if you don't already have it.
2. Download `Hangman.py` from this repo.
3. Open a terminal in that folder and type:

\`\`\`
python3 Hangman.py
\`\`\`

4. Just follow the prompts and guess a letter at a time.

## Files in this repo

- `Hangman.py` – the actual game code
- `README.md` – this file, explaining the project

## Note

This was built as a beginner project, so I kept the code simple and easy to follow rather than adding extra complexity.
