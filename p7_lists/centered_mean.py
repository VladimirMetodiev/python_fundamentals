def get_centered_average(nums):
    nums.sort()

    total, size = 0, 0

    for j in range(1, len(nums) - 1):
        total += nums[j]
        size += 1

    return total // size

nums = [int(j) for j in input().split(',')] # length >= 3
print(get_centered_average(nums))





# Description

# Return the "centered" average of an array of ints, which we'll say 
# is the mean average of the values, except ignoring the largest and 
# smallest values in the array. If there are multiple copies of the 
# smallest value, ignore just one copy, and likewise for the largest 
# value. Use int division to produce the final average. You may assume 
# that the array is length 3 or more.
