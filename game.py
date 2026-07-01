import random

# Predefined list of words
words = ["apple", "banana", "mango", "grapes", "orange"]

# Select a random word
word = random.choice(words)

# Display with underscores
display = ["_"] * len(word)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("===== HANGMAN GAME =====")

while wrong_guesses < max_wrong and "_" in display:
    print("\nWord:", " ".join(display))
    print("Guessed Letters:", guessed_letters)
    print("Wrong Guesses Left:", max_wrong - wrong_guesses)

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if letter is in the word
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        wrong_guesses += 1
        print("Wrong!")

# Final Result
if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The correct word was:", word)
