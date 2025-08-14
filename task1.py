import random

# Predefined list of words
word_list = ["python", "hangman", "developer", "program", "code"]

# Randomly choose a word
secret_word = random.choice(word_list)
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("🎯 Welcome to Hangman!")
print(f"You have {max_wrong_guesses} chances to guess the word.")

# Main game loop
while wrong_guesses < max_wrong_guesses:
    # Display current progress
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"
    print("Word: ", display_word)

    # Check win condition
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", secret_word)
        break

    # Take input
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter a single valid letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You've already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in secret_word:
        print("✅ Good guess!")
    else:
        wrong_guesses += 1
        print(f"❌ Wrong guess! You have {max_wrong_guesses - wrong_guesses} tries left.")

# Lose condition
if wrong_guesses == max_wrong_guesses:
    print("💀 Game over! The word was:", secret_word)
