
import random

words = {
    "technology": ["PYTHON", "COMPUTER", "SOFTWARE", "DATABASE"],
    "animals": ["TIGER", "ELEPHANT", "GIRAFFE", "DOLPHIN"],
    "fruits": ["MANGO", "ORANGE", "BANANA", "PAPAYA"],
    "countries": ["INDIA", "JAPAN", "CANADA", "AUSTRALIA"]
}

# Select a random category and word
category = random.choice(list(words.keys()))
word = random.choice(words[category])

print("================================")
print("       HANGMAN GAME")
print("================================")

print("Category:", category)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

while wrong_guesses < max_attempts:

    # Display the word
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong guesses:", wrong_guesses, "/", max_attempts)

    # Check if the player has won
    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You guessed the word!")
        break

    guess = input("Guess a letter: ").upper()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

else:
    print("\nGame Over!")
    print("The correct word was:", word)

print("\nThanks for playing!")
