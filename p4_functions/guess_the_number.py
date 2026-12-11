import random
import sys

def generate():
    return random.randint(1, 1000)

print('The computer will generate a number between 1 and 1000 inclusive.\nTry to guess the number.\nTo exit enter 0.')

score = 0
iterations = 0

while True:

    n = generate()
    print('*' * 16, 'NEW GAME', '*' * 15)
    
    while True:
        try:
            number = int(input('Enter a number between 1 and 1000 inclusive: '))
            if number == 0:
                print(f'\nYour score is {score}.\n')
                print('*' * 15, 'GAME OVER', '*' * 15)
                sys.exit(0)
            iterations += 1
            if number > n:
                print('The number is smaller than your guess.')
            elif number < n:
                print('The number is bigger than your guess.')
            else:
                print('Success! You guessed the number.')
                break
        except ValueError:
            print('This is not an integer.', file=sys.stderr)

    score += 1

    print(f'Your current score is {score}. You made {iterations} attempts.')
    iterations = 0

