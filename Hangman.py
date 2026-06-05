import random

# Step 1: Predefined word list
words = ["apple", "banana", "grape", "orange", "mango"]

# Step 2: Randomly choose a word
word = random.choice(words)

# Step 3: Create empty display
guessed_letters = []
attempts = 6

print("🎮 Welcome to Hangman Game!")

# Step 4: Game loop
while attempts > 0:
    display = ""

    # Show guessed letters and blanks
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check if user has guessed the word
    if "_" not in display:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    # Take input
    guess = input("Enter a letter: ").lower()

    # Check input
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check correct or wrong guess
    if guess in word:
        print("✅ Correct guess!")
    else:
        attempts -= 1
        print("❌ Wrong guess! Attempts left:", attempts)

# If attempts end
if attempts == 0:
    print("💀 Game Over! The word was:", word)