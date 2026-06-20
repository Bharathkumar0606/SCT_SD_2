import random

print("=== Number Guessing Game ===")

while True:
    # Select difficulty
    print("\nSelect Difficulty:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-500, 5 attempts)")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        upper_limit = 50
        max_attempts = 10
    elif choice == "2":
        upper_limit = 100
        max_attempts = 7
    elif choice == "3":
        upper_limit = 500
        max_attempts = 5
    else:
        print("Invalid choice! Defaulting to Medium level.")
        upper_limit = 100
        max_attempts = 7

    secret_number = random.randint(1, upper_limit)
    attempts = 0

    print(f"\nI have chosen a number between 1 and {upper_limit}.")
    print(f"You have {max_attempts} attempts to guess it.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too Low!")

            elif guess > secret_number:
                print("Too High!")

            else:
                score = (max_attempts - attempts + 1) * 10
                print("\n🎉 Congratulations!")
                print(f"You guessed the number in {attempts} attempts.")
                print(f"Your score is: {score}")
                break

            print(f"Remaining attempts: {max_attempts - attempts}")

        except ValueError:
            print("Please enter a valid number.")

    else:
        print("\nGame Over!")
        print(f"The correct number was {secret_number}")

    play_again = input("\nDo you want to play again? (y/n): ").lower()

    if play_again != "y":
        print("Thank you for playing!")
        break