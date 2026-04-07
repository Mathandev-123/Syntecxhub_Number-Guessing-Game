import random

def choose_difficulty():
    print("\nSelect Difficulty Level:")
    print("1. Easy (1 to 50)")
    print("2. Medium (1 to 100)")
    print("3. Hard (1 to 200)")

    while True:
        choice = input("Enter choice (1/2/3): ")
        if choice == '1':
            return 50
        elif choice == '2':
            return 100
        elif choice == '3':
            return 200
        else:
            print("Invalid choice! Please try again.")

def play_game(best_score):
    max_range = choose_difficulty()
    number = random.randint(1, max_range)
    attempts = 0

    print(f"\nI have selected a number between 1 and {max_range}. Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low! Try again.")
            elif guess > number:
                print("Too high! Try again.")
            else:
                print(f"\nCorrect! You guessed it in {attempts} attempts.")

                if best_score is None or attempts < best_score:
                    print("New Best Score!")
                    best_score = attempts
                else:
                    print(f" Best Score so far: {best_score} attempts")

                return best_score

        except ValueError:
            print("Please enter a valid number!")

def main():
    print("===== Number Guessing Game =====")
    best_score = None

    while True:
        best_score = play_game(best_score)

        replay = input("\nDo you want to play again? (y/n): ").lower()
        if replay != 'y':
            print("\nThanks for playing! ")
            break

if __name__ == "__main__":
    main()