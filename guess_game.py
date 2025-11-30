import random

def guess_the_number():
    print("🎯 Welcome to the Guess the Number Game!")
    print("I'm thinking of a number between 1 and 100.")
    print("You have 7 attempts to guess it.")
    print("You will also receive hints to help you.\n")

    secret_number = random.randint(1, 100)
    attempts = 7

    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"Attempt {attempt}/{attempts} - Enter your guess: "))

            if guess < 1 or guess > 100:
                print("⚠️ Please enter a number between 1 and 100.\n")
                continue

            if guess == secret_number:
                print(f"🎉 Congratulations! You guessed the number in {attempt} attempts!")
                break

            if guess < secret_number:
                print("📉 Too low!")
            else:
                print("📈 Too high!")

            difference = abs(secret_number - guess)

            if difference <= 5:
                print("🔥 Hint: You're VERY close!")
            elif difference <= 10:
                print("Hint: You're getting warm.")
            else:
                print("❄️ Hint: You're far away.")

            if secret_number % 2 == 0:
                print("🔍 Bonus Hint: The number is EVEN.\n")
            else:
                print("🔍 Bonus Hint: The number is ODD.\n")

        except ValueError:
            print("❌ Invalid input! Please enter a number.\n")

    else:
        print(f" Sorry, you're out of attempts. The number was {secret_number}.")

    print("\nThanks for playing! 👋")

guess_the_number()