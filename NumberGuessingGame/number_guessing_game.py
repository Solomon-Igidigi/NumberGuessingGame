import random

def number_guessing_game():
    print("🎲 Welcome to the Number Guessing Game!")

    while True:
        try:
            min_num = int(input("Enter the minimum number: "))
            max_num = int(input("Enter the maximum number: "))

            if min_num >= max_num:
                print("Minimum should be less than maximum. Try again.\n")
                continue
        except ValueError:
            print("Please enter valid numbers for the range.\n")
            continue

        number_to_guess = random.randint(min_num, max_num)
        max_attempts = 10
        attempts = 0

        print(f"\n I'm thinking of a number between {min_num} and {max_num}.")
        print(f"You have {max_attempts} attempts to guess it.\n")

        while attempts < max_attempts:
            try:
                guess = int(input(f"Attempt {attempts + 1}: Enter your guess: "))
                attempts += 1

                if guess < min_num or guess > max_num:
                    print(f"Please guess a number within the range {min_num}-{max_num}.\n")
                    continue

                if guess < number_to_guess:
                    print("Too low.\n")
                elif guess > number_to_guess:
                    print("Too high.\n")
                else:
                    print(f"🎉 Correct! You guessed it in {attempts} attempts.\n")
                    break
            except ValueError:
                print("Invalid input. Please enter a number.\n")

        else:
            print(f"😢 Game Over! The correct number was {number_to_guess}.\n")

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thanks for playing! 👋")
            break

if __name__ == "__main__":
    number_guessing_game()
