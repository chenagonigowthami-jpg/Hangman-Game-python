import random

words = ["python", "programming", "hangman", "computer", "science", "developer", "keyboard", "internet"]

word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6
guessed_letters = []

print("Welcome to Hangman Game!")
print(" ".join(guessed))

while attempts > 0 and "_" in guessed:
    guess = input("\nGuess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue
    guessed_letters.append(guess)

    if guess in word:
        print("Correct!")
        for i, letter in enumerate(word):
            if letter == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print(f"Wrong! You have {attempts} attempts left.")

    print(" ".join(guessed))

if "_" not in guessed:
    print(f"\nCongratulations! You guessed the word: {word}")
else:
    print(f"\nGame Over! The word was: {word}")
