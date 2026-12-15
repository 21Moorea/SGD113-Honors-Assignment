
"""A small number-guessing game for practicing Python basics."""

import random


def get_guess():
    """Ask for a whole-number guess and keep asking until it is valid."""
    while True:
        answer = input("Guess a number from 1 to 20: ")

        if answer.isdigit():
            guess = int(answer)
            if 1 <= guess <= 20:
                return guess

        print("Please enter a whole number from 1 to 20.")


def play_game():
    """Play one round and return when the player wins or runs out of turns."""
    secret_number = random.randint(1, 20)
    attempts_left = 5

    print("\nI'm thinking of a number from 1 to 20.")

    while attempts_left > 0:
        print(f"Attempts left: {attempts_left}")
        if attempts_left == 1:
            parity = "even" if secret_number % 2 == 0 else "odd"
            print(f"Hint: The secret number is {parity}.")

        guess = get_guess()

        if guess == secret_number:
            print("You got it! Great guessing.")
            return
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        attempts_left -= 1

    print(f"Out of attempts! The number was {secret_number}.")


def main():
    """Run rounds until the player chooses to stop."""
    print("Welcome to the Number Guessing Game!")

    while True:
        play_game()
        play_again = input("\nWould you like to play again? (y/n): ").lower()

        if play_again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
