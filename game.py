"""Classic higher-or-lower guessing game."""
import random


def play(low=1, high=100):
    secret = random.randint(low, high)
    tries = 0
    print(f"I'm thinking of a number between {low} and {high}.")
    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        tries += 1
        if guess < secret:
            print("Higher.")
        elif guess > secret:
            print("Lower.")
        else:
            print(f"Correct! You got it in {tries} tries.")
            return tries


if __name__ == "__main__":
    play()
