import random

WORDS = ["python", "hangman", "computer", "keyboard", "science"]
MAX_INCORRECT = 6


def choose_word():
    return random.choice(WORDS)


def display_progress(word, guessed_letters):
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def play_hangman():
    word = choose_word()
    guessed_letters = []
    incorrect_guesses = 0

    print("Welcome to Hangman!")
    print(f"The word has {len(word)} letters.")

    while incorrect_guesses < MAX_INCORRECT:
        print("\n" + display_progress(word, guessed_letters))
        print(f"Incorrect guesses: {incorrect_guesses}/{MAX_INCORRECT}")

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
            if all(letter in guessed_letters for letter in word):
                print("\n" + display_progress(word, guessed_letters))
                print(f"Congratulations! You guessed the word: {word}")
                break
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")
    else:
        print(f"\nGame over! You've run out of guesses. The word was: {word}")

    play_again = input("\nWould you like to play again? (y/n): ").lower().strip()
    if play_again == "y":
        play_hangman()
    else:
        print("Thanks for playing!")


if __name__ == "__main__":
    play_hangman()