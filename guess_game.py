import random

def guess_the_number():
    print("====================================")
    print("         Guess The Number Game       ")
    print("====================================")
    print("Instructions:")
    print("👉 I have selected a number between 1 and 100.")
    print("👉 Try to guess the number.")
    print("👉 After each guess, I will tell you if it's Higher or Lower.")
    print("------------------------------------")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("\nEnter your guess (1-100): "))
        except ValueError:
            print("⚠ Please enter a valid number!")
            continue

        attempts += 1

        if guess < 1 or guess > 100:
            print("⚠ Your guess must be between 1 and 100.")
            continue

        if guess < secret_number:
            print("📌 Hint: Go Higher ⬆")
        elif guess > secret_number:
            print("📌 Hint: Go Lower ⬇")
        else:
            print("\n🎉 Congratulations! You guessed the correct number!")
            print(f"✔ The number was: {secret_number}")
            print(f"✔ You guessed it in {attempts} attempts 🎯")
            break

    print("\nThanks for playing!")
    print("====================================")


# Run the game
guess_the_number()
