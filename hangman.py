import random

# List of 5 predefined words
words = ["apple", "tiger", "python", "school", "flower"]

# Select a random word
word = random.choice(words)

# Variables
guessed_letters = []
attempts = 6

print("Welcome to Hangman Game!")

while attempts > 0:

    # Display the word with blanks
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts remaining:", attempts)

    # Check if the word is guessed
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break

    guess = input("Guess a letter: ").lower()

    # Check the input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1

else:
    print("\nGame Over!")
    print("The correct word was:", word)