import sys

def count_the_positive_numbers(numbers):
    counter = 0
    for n in numbers:
        if n > 0:
            counter += 1
    return counter

try:
    data = input('Enter numbers separated by a space: ').split(',')
    numbers = [int(j) for j in data]
    print(count_the_positive_numbers(numbers))
except ValueError:
    print('Invalid number', file=sys.stderr)
