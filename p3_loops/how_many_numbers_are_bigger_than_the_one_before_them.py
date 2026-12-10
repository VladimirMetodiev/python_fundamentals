import sys

def count_the_bigger_numbers(nums):
    counter = 0
    for j in range(1, len(nums)):
        if nums[j - 1] < nums[j]:
            counter += 1
    return counter

try:
    numbers = [int(j) for j in input().split(',')]
    print(count_the_bigger_numbers(numbers))
except ValueError:
    print('Invalid number', file=sys.stderr)
