import sys
from collections.abc import Sequence

def linear_search(numbers: Sequence[int], target: int) -> int:
    for index in range(0, len(numbers)):
        if numbers[index] == target:
            return index

    return -1

try:
    numbers = [int(n) for n in input().split(',')] # 55,16,-3,49,-60,100,31,0,-28,40,14,83,2,13,76
    target = int(input())
    print(linear_search(numbers, target))
except ValueError:
    print('This is not an integer.', file=sys.stderr)
