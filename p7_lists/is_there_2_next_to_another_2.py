def has_it_2_next_to_2(nums):
    length = len(nums)

    if length == 0:
        return False

    index = 0

    while index < length - 1:
        if nums[index] == 2 and nums[index + 1] == 2:
            return True
        index += 1

    return False

nums = [int(j) for j in input().split(',')]
print(has_it_2_next_to_2(nums))
