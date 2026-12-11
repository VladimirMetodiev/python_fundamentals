import random
import sys

MIN = 1
MAX = 1000

def generate(low=MIN, high=MAX):
    return random.randint(low, high)

def play_round(secret_number):
    attempts = 0
    number = 0

    while True:
        try:
            number = int(input(f'Enter a number between {MIN} and {MAX} inclusive: '))
        except ValueError:
            print('This is not an integer.', file=sys.stderr)
            continue
		
        if number == 0:
            return None
		
        attempts += 1
		
        if number > secret_number:
            print('The number is smaller than your guess.')
        elif number < secret_number:
            print('The number is bigger than your guess.')
        else:
            print('Success! You guessed the number.')
            return attempts

def main():
    print(f'The computer will generate a number between {MIN} and {MAX} inclusive.\nTry to guess the number.\nTo exit enter 0.')

    score = 0

    while True:
        secret_number = generate()
        print('*' * 16, 'NEW GAME', '*' * 15)

        attempts = play_round(secret_number)

        if attempts == None:
            print(f'\nYour score is {score}.\n')
            print('*' * 15, 'GAME OVER', '*' * 15)
            sys.exit(0)

        score += 1
        print(f'Your current score is {score}. You made {attempts} attempts.')


if __name__ == '__main__':
    main()
