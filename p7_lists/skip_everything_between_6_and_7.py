def skip_between_six_and_seven(nums):
    length = len(nums)

    if length == 0:
        return 0

    sum_numbers = 0
    index = 0

    while index < length:
        current = nums[index]

        if current == 6:
            while current != 7:
                index += 1
                if index == length:
                    break
                current = nums[index]
        else:
            sum_numbers += current
        
        index += 1

    return sum_numbers

nums = [int(j) for j in input().split(',')]
print(skip_between_six_and_seven(nums))
