#We import random as the program will be based on number guess
import random

#Introduction of the statement
print("I am thinking of a 3-digit number. Try to guess what it is.")

#Number of digits to guess in the game
num_digit = 3

#Number of maximum guesses in the game.
max_guess = 10

def get_secret_num(num_digits):
    """Returns a string of num_digits unique random digits."""
    digits = list('0123456789')
    random.shuffle(digits)
    return ''.join(digits[:num_digits])

def get_clues(guess, secret_num):
    """Returns a string with the pico, fermi, bagels clues."""
    if guess == secret_num:
        return 'You got it!'

    clues = []
    for i in range(len(guess)):
        if guess[i] == secret_num[i]:
            clues.append('Fermi')
        elif guess[i] in secret_num:
            clues.append('Pico')
    if not clues:
        return 'Bagels'
    clues.sort()
    return ' '.join(clues)

def is_valid_guess(guess, num_digits):
    return len(guess) == num_digits and guess.isdigit() and len(set(guess)) == num_digits

def main():
    print('''Bagels: a deductive logic game.
I am thinking of a {}-digit number with no repeated digits.
Try to guess what it is. Here are some clues:
When I say:    That means:
  Pico         One digit is correct but in the wrong position.
  Fermi        One digit is correct and in the right position.
  Bagels       No digit is correct.
You have {} guesses to get it.
'''.format(num_digit, max_guess))

    while True:
        secret_num = get_secret_num(num_digit)
        # print('DEBUG: Secret number is {}'.format(secret_num))  # Uncomment for debugging
        num_guesses = 1
        while num_guesses <= max_guess:
            guess = ''
            while not is_valid_guess(guess, num_digit):
                guess = input('Guess #{}: '.format(num_guesses))
            clues = get_clues(guess, secret_num)
            print(clues)
            if guess == secret_num:
                play_again = input('You got it! Do you want to play again? (yes or no): ').lower()
                if play_again.startswith('n'):
                    print('Thanks for playing!')
                    return
                else:
                    break
            num_guesses += 1

        if guess != secret_num:
            print('You ran out of guesses. The answer was {}.'.format(secret_num))
            play_again = input('Do you want to play again? (yes or no): ').lower()
            if play_again.startswith('n'):
                print('Thanks for playing!')
                return

if __name__ == '__main__':
    main()