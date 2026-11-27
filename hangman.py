"""Hangman - a simple command-line game using only the Python standard library."""

import os
import random

WORD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.txt")
MIN_LENGTH = 4    # skip tiny words like "a", "to", "pm"
MAX_LENGTH = 12

# Fallback list, used if words.txt is missing or empty
FALLBACK_WORDS = [
    "python", "keyboard", "elephant", "mountain", "library", "chocolate",
    "adventure", "universe", "computer", "football", "umbrella", "notebook",
    "dinosaur", "triangle", "painting", "journey", "pyramid", "volcano",
    "festival", "treasure", "lantern", "backpack", "satellite", "whisper",
]

# Words in the downloaded list that don't suit a casual game (extend as needed)
BLOCKLIST = {
    "naked", "sucking", "lingerie", "fetish", "nutten", "titten", "porn",
    "thumbzilla", "pichunter", "voyeurweb", "voyuer", "spanking", "shaved",
    "babes", "teen", "teens", "lesbian", "lesbians", "gay", "adult",
    "mature", "sexual", "sexuality", "casino", "poker", "gambling",
}


def load_words(path=WORD_FILE):
    """Load words from a text file (one per line), keeping only clean, playable ones."""
    try:
        with open(path, encoding="utf-8") as f:
            words = {line.strip().lower() for line in f}
    except OSError:
        return FALLBACK_WORDS

    words = [
        w for w in words
        if w.isascii() and w.isalpha()
        and MIN_LENGTH <= len(w) <= MAX_LENGTH
        and w not in BLOCKLIST
    ]
    return words or FALLBACK_WORDS


WORDS = load_words()

MAX_MISTAKES = 6

# One ASCII stage per number of mistakes (0 to 6)
STAGES = [
    # 0 mistakes
    """
   +---+
   |   |
       |
       |
       |
       |
=========""",
    # 1
    """
   +---+
   |   |
   O   |
       |
       |
       |
=========""",
    # 2
    """
   +---+
   |   |
   O   |
   |   |
       |
       |
=========""",
    # 3
    """
   +---+
   |   |
   O   |
  /|   |
       |
       |
=========""",
    # 4
    """
   +---+
   |   |
   O   |
  /|\\  |
       |
       |
=========""",
    # 5
    """
   +---+
   |   |
   O   |
  /|\\  |
  /    |
       |
=========""",
    # 6
    """
   +---+
   |   |
   O   |
  /|\\  |
  / \\  |
       |
=========""",
]


def mask_word(word, guessed):
    """Return the word with unguessed letters shown as underscores."""
    return " ".join(letter.upper() if letter in guessed else "_" for letter in word)


def get_guess(guessed, wrong):
    """Prompt until the player enters a single new letter."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (A-Z).")
        elif guess in guessed or guess in wrong:
            print(f"You already guessed '{guess.upper()}'. Try another.")
        else:
            return guess


def play_game():
    secret = random.choice(WORDS)
    correct = set()   # correctly guessed letters
    wrong = set()     # incorrectly guessed letters

    print("\n=== HANGMAN ===")

    while True:
        mistakes = len(wrong)
        print(STAGES[mistakes])
        print(f"\nWord:  {mask_word(secret, correct)}")
        print(f"Wrong: {' '.join(sorted(l.upper() for l in wrong)) or '-'}")
        print(f"Mistakes left: {MAX_MISTAKES - mistakes}\n")

        # Win: every letter in the secret word has been guessed
        if set(secret) <= correct:
            print(f"🎉 You won! The word was '{secret.upper()}'.")
            return

        # Lose: used up all allowed mistakes
        if mistakes >= MAX_MISTAKES:
            print(f"💀 You lost! The word was '{secret.upper()}'.")
            return

        guess = get_guess(correct, wrong)
        if guess in secret:
            correct.add(guess)
            print(f"Nice! '{guess.upper()}' is in the word.")
        else:
            wrong.add(guess)
            print(f"Sorry, '{guess.upper()}' is not in the word.")


def main():
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
