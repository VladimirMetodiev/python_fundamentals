from functools import cmp_to_key
import heapq

numbers = [25, 16, 0, 48, 2]
numbers.sort()
print(numbers)
print('-' * 50)

fruits = ['plum', 'apple', 'pear', 'apricot', 'grapes']
fruits.sort()
print(fruits)
print('-' * 50)

integers = [5, 14, 208, -37, 1978, 0, 68, -523, 728, 144]
sorted_numbers = sorted(integers)
print(sorted_numbers)
print('-' * 50)

vegetables = ['onion', 'tomato', 'pepper', 'cabbage', 'cucumber', 'lettuce']
sorted_vegetables = sorted(vegetables)
print(sorted_vegetables)
print('-' * 50)

# Сортиране в обратен ред
another_numbers = [8, 3, 10, 0, 7]
print(sorted(another_numbers, reverse=True))
print('-' * 50)

# Сортиране по абсолютна стойност
sorted_abs = sorted(integers, key=abs)
print(sorted_abs)
print('-' * 50)

# Сортиране по дължина
words = ['data', 'bright', 'constitution', 'bread', 'ink', 'molecule']
print(sorted(words, key=len))
print('-' * 50)

# Сортиране по последна буква
another_fruits = ['pear', 'banana', 'plum', 'cherry', 'apple', 'apricot', 'fig', 'grapes']
print(sorted(another_fruits, key=lambda w: w[-1]))
print('-' * 50)

# Сортиране, като се игнорира регистъра
bg_fruits = ['Pear', 'apple', 'PLUM', 'Apricot']
print(sorted(bg_fruits, key=str.lower))
print('-' * 50)

# По-старият начин за сортиране в Python
nums = [1024, 128, 2048, 512, 4096, 256]

def compare(a, b):
    return a - b

def reverse(a, b):
    return b - a

print(sorted(nums, key=cmp_to_key(compare)))
print(sorted(nums, key=cmp_to_key(reverse)))
print('-' * 50)

# Сортиране на по-сложни обекти

students = [
    {'name': 'Божидар', 'grade': 5.75}, 
    {'name': 'Борислава', 'grade': 5.0}, 
    {'name': 'Ралица', 'grade': 5.0}, 
    {'name': 'Владимир', 'grade': 6.0}
]

print(sorted(students, key=lambda s: s['name']))
print(sorted(students, key=lambda s: s['grade']))
print(sorted(students, key=lambda s: (-s['grade'], s['name'])))
print('-' * 50)

# Big Data
data = list(range(1, 1000001))

print(heapq.nsmallest(5, data))
print(heapq.nlargest(5, data))
print('-' * 50)
