# ПРИНЦИПНА СХЕМА:
# new_set = {expression for member in iterable if condition}

new_set_1 = {s for s in [1, 2, 1, 3, 2]}
print(new_set_1)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
new_set_2 = {s for s in numbers if s % 2 == 0}
print(new_set_2)

text = 'He who has overcome his fears will truly be free.'.lower()
new_set_3 = {w for w in text.split()}
print(new_set_3)

nums = [2, 4, 8, 16, 32, 64]
sum_of_squares = sum(n ** 2 for n in nums)
print(sum_of_squares)
