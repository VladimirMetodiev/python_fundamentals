def get_difference(nums: list) -> int:
    max = -1000000000000
    min = 1000000000000

    for val in nums:
        if max < val:
            max = val
        if min > val:
            min = val

    return abs(max - min)

nums = [int(j) for j in input().split(',')]
print(get_difference(nums))





# Description

# Given an array length 1 or more of ints, return the difference 
# between the largest and smallest values in the array.



# Tests

# 1
# 0

# 5,5
# 0

# 1,11
# 10

# 11,1
# 10

# 10,-2
# 12

# 10,0
# 10

# 10,3,5,6
# 7

# 7,2,10,9
# 8

# 2,10,7,2
# 8

# 22,-15,0,4,22,33,16,-30,60,28,45,31
# 90
