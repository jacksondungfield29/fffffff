import random


def choose_difficulty():
    """Return the maximum number and allowed attempts."""
    difficulties = {
        "1": ("Easy", 20, 8),
        "2": ("Medium", 50, 7),
        "3": ("Hard", 100, 6),
    }

    print("\nChoose a difficulty:")
    print("1. Easy   - Number from 1 to 20, 8 attempts")
    print("2. Medium - Number from 1 to 50, 7 attempts")
    print("3. Hard   - Number from 1 to 100, 6 attempts")

    while True:
        choice = input("Enter 1, 2, or 3: ").strip()

        if choice in difficulties:
            return difficulties[choice]

        print("Please enter 1, 2, or 3.")


def get_guess(maximum):
    """Read and validate the player's guess."""
    while True:
        value = input(f"Enter a number from 1 to {maximum}: ").strip()

        try:
            guess = int(value)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 1 <= guess <= maximum:
            return guess

        print(f"Your number must be between 1 and {maximum}.")


def play_game():
    """Play one round and return the player's score."""
    difficulty, maximum, attempts = choose_difficulty()
    secret_number = random.randint(1, maximum)

    print(f"\n{difficulty} mode started!")
    print(f"You have {attempts} attempts to find the secret number.")

    previous_guesses = []

    for attempt in range(1, attempts + 1):
        remaining = attempts - attempt
        print(f"\nAttempt {attempt} of {attempts}")

        guess = get_guess(maximum)

        if guess in previous_guesses:
            print("You already guessed that number.")
        previous_guesses.append(guess)

        if guess == secret_number:
            score = remaining * 100 + 100
            print(f"\nYou won! The number was {secret_number}.")
            print(f"Your score: {score}")
            return score

        difference = abs(secret_number - guess)

        if guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        if difference <= 3:
            print("Very hot!")
        elif difference <= 10:
            print("Warm.")
        else:
            print("Cold.")

        if remaining:
            print(f"Attempts remaining: {remaining}")

    print(f"\nGame over! The secret number was {secret_number}.")
    return 0


def main():
    print("=" * 38)
    print("       SECRET NUMBER CHALLENGE")
    print("=" * 38)

    total_score = 0

    while True:
        total_score += play_game()
        print(f"\nTotal score: {total_score}")

        replay = input("Play again? (y/n): ").strip().lower()
        if replay not in {"y", "yes"}:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
