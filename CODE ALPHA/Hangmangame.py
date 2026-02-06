import random

def get_word(level):
    easy = ["cat", "dog", "pen", "sun", "book"]
    medium = ["python", "laptop", "hangman", "coding"]
    hard = ["programming", "developer", "artificial", "intelligence"]

    if level == 1:
        return random.choice(easy)
    elif level == 2:
        return random.choice(medium)
    else:
        return random.choice(hard)

def play_hangman():
    print("\n🎮 WELCOME TO HANGMAN GAME 🎮")
    print("Choose Difficulty Level:")
    print("1. Easy  2. Medium  3. Hard")

    level = int(input("Enter level (1/2/3): "))
    secret_word = get_word(level)

    guessed = []
    attempts = 6
    score = 0
    hint_used = False

    while attempts > 0:
        display = ""
        for letter in secret_word:
            display += letter + " " if letter in guessed else "_ "

        print("\nWord:", display.strip())
        print("Attempts Left:", attempts)

        if "_" not in display:
            score += attempts * 10
            print("\n🎉 YOU WON!")
            print("Word:", secret_word)
            print("Score:", score)
            break

        choice = input("Enter letter or type 'hint': ").lower()

        if choice == "hint" and not hint_used:
            hint_used = True
            revealed = random.choice([c for c in secret_word if c not in guessed])
            guessed.append(revealed)
            print(f"💡 Hint used! Letter revealed: {revealed}")
            continue

        if not choice.isalpha() or len(choice) != 1:
            print("❌ Enter only ONE alphabet.")
            continue

        if choice in guessed:
            print("⚠ Already guessed.")
            continue

        guessed.append(choice)

        if choice in secret_word:
            print("✅ Correct!")
            score += 5
        else:
            attempts -= 1
            print("❌ Wrong!")

    else:
        print("\n💀 GAME OVER")
        print("Correct word was:", secret_word)

def main():
    while True:
        play_hangman()
        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("👋 Thanks for playing!")
            break

main()