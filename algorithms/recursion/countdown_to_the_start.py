import sys

def countdown(number):
    if number == 0:
        print('START')
        return
    print(number)
    countdown(number - 1)

try:
    number = int(input('Enter an integer: '))
    countdown(number)
except ValueError:
    print('This ia not an integer.', file=sys.stderr)
