import random
import sys

try:
    n = int(input('Enter number of throws: '))
    heads = 0
    tails = 0

    for j in range(n):
        num = random.randint(0, 1)

        if num == 0:
            heads += 1
        else:
            tails += 1

    print(f'Heads == {heads}\nTails == {tails}')
except ValueError:
    print('This is not an integer!', file=sys.stderr)
