"""Python - Cows and Bulls game"""

import random


def get_digits(num):
    """Return the digits of a number as a list of ints."""
    return [int(i) for i in str(num)]


def no_duplicates(num):
    """True if the number has no repeated digits."""
    digits = get_digits(num)
    return len(digits) == len(set(digits))


def generate_num():
    """Generate a 4-digit number with no repeated digits."""
    while True:
        num = random.randint(1000, 9999)
        if no_duplicates(num):
            return num


def bulls_cows(num, guess):
    """Return [bulls, cows] for the guess."""
    secret = get_digits(num)
    attempt = get_digits(guess)
    bulls = cows = 0

    for s, g in zip(secret, attempt):
        if g == s:
            bulls += 1
        elif g in secret:
            cows += 1

    return [bulls, cows]


def ask_tries():
    while True:
        try:
            tries = int(input("Enter number of tries: "))
            if tries >= 1:
                return tries
            print("Tries must be at least 1.")
        except ValueError:
            print("Please enter a valid number.")


def main():
    secret = generate_num()
    tries = ask_tries()

    while tries > 0:
        try:
            guess = int(input(f"Enter your guess ({tries} tries left): "))
        except ValueError:
            print("Please enter a valid 4-digit number.")
            continue

        if guess < 1000 or guess > 9999:
            print("Enter 4 digit number only. Try again.")
            continue

        if not no_duplicates(guess):
            print("Number should not have repeated digits. Try again.")
            continue

        bulls, cows = bulls_cows(secret, guess)
        print(f"{bulls} bulls, {cows} cows")
        tries -= 1

        if bulls == 4:
            print("You guessed right!")
            break
    else:
        print(f"You ran out of tries. Number was {secret}")


if __name__ == "__main__":
    main()