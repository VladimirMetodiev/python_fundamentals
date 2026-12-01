def sum_without_the_unlucky_numbers(nums):
    length = len(nums)

    if length == 0:
        return 0

    total = 0
    index = 0

    while index < length:
        current = nums[index]

        if current == 13:
            index += 2
        else:
            total += current
            index += 1

    return total

nums = [int(j) for j in input().split(',')]
print(sum_without_the_unlucky_numbers(nums))



# БЕЛЕЖКИ ПО ЗАДАЧАТА:

# Ако имам 13,1,5 сумата е 5.
# Ако имам 13,13,5 сумата отново е 5, защото след първата 13-ка пропускаме втората.
