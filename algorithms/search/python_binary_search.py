import sys
from collections.abc import Sequence

def binary_search(numbers: Sequence[int], target: int) -> int:
    # В Python `if not numbers` е равнозначно на `if numbers == None or len(numbers) == 0`
    if not numbers:
        return -1

    left = 0
    right = len(numbers) - 1

    while left <= right:
        # В Python типът `int` няма ограничения, затова мога да нипиша `(right + left) // 2`.
        middle = left + (right - left) // 2

        if numbers[middle] == target:
            return middle
        elif numbers[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1

try:
    numbers = [int(n) for n in input().split(',')] # 2,4,8,16,32,64,128,256
    target = int(input())
    numbers.sort()
    index = binary_search(numbers, target)
    print(f'Index: {index}' if index > -1 else str(index))
except ValueError:
    print('This is not an integer.', file=sys.stderr)
