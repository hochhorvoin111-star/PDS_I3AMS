"""Bagels, by Al Sweigart al@inventwithpython.com
A deductive logic game where you must guess a number based on clues.
Tags: short, game, puzzle"""

import random

NUM_DIGITS = 3   # Must be between 1 and 10.
MAX_GUESSES = 10

if not 1 <= NUM_DIGITS <= 10:
    raise ValueError("NUM_DIGITS must be between 1 and 10.")


def main():
    print(f'''Bagels, a deductive logic game.
By Al Sweigart al@inventwithpython.com

I am thinking of a {NUM_DIGITS}-digit number with no repeated digits.
Try to guess what it is. Here are some clues:
When I say:    That means:
  Pico         One digit is correct but in the wrong position.
  Fermi        One digit is correct and in the right position.
  Bagels       No digit is correct.

For example, if the secret number was 248 and your guess was 843, the
clues would be Fermi Pico.''')

    while True:  # Main game loop.
        secretNum = getSecretNum()
        print('I have thought up a number.')
        print(f'You have {MAX_GUESSES} guesses to get it.')

        for numGuesses in range(1, MAX_GUESSES + 1):
            guess = getGuess(numGuesses)
            print(getClues(guess, secretNum))

            if guess == secretNum:
                break  # Correct guess.
        else:
            # Runs only if the loop finished without break.
            print('You ran out of guesses.')
            print(f'The answer was {secretNum}.')

        print('Do you want to play again? (yes or no)')
        if not input('> ').lower().startswith('y'):
            break

    print('Thanks for playing!')


def getGuess(numGuesses):
    """Ask until the player enters a valid guess."""
    while True:
        print(f'Guess #{numGuesses}:')
        guess = input('> ').strip()

        if len(guess) != NUM_DIGITS or not (guess.isascii() and guess.isdigit()):
            print(f'Please enter a {NUM_DIGITS}-digit number (0-9 only).')
        elif len(set(guess)) != NUM_DIGITS:
            print('Digits must not repeat. Try again.')
        else:
            return guess


def getSecretNum():
    """Returns a string made up of NUM_DIGITS unique random digits."""
    numbers = list('0123456789')
    random.shuffle(numbers)
    return ''.join(numbers[:NUM_DIGITS])


def getClues(guess, secretNum):
    """Returns the pico, fermi, bagels clues for a guess."""
    if guess == secretNum:
        return 'You got it!'

    clues = []
    for i in range(len(guess)):
        if guess[i] == secretNum[i]:
            clues.append('Fermi')
        elif guess[i] in secretNum:
            clues.append('Pico')

    if not clues:
        return 'Bagels'

    clues.sort()  # Alphabetical order hides which position is which.
    return ' '.join(clues)


if __name__ == '__main__':
    main()