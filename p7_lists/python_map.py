# В Python методът `map()` се използва, за прилагане на функция към всички елементи, 
# на един или повече итерируеми обекти.

# ПРИНЦИПНА СХЕМА
# map(function, iterable, ...)

# БЕЛЕЖКА: `map()` връща обект от тип `map`. Този обект мога да го превърна в списък.

numbers = [2, 4, 8, 16, 32]

def square(x):
    return x ** 2

squared = map(square, numbers)
result = list(squared)
print(result)
print('=' * 50)

# С използването на lambda
numbers = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
result = list(map(lambda n: n * 3, numbers))
print(result)
print('=' * 50)

# Използване на `map()` за "превръщане на типове"
source = ['100', '94', '144', '120', '88']
int_numbers = list(map(int, source))
print(int_numbers)
print('=' * 50)

# Използване на `map()` за обработване на два списъка едновременно
the_first = [60, 81, 50, 48, 100]
the_second = [45, -1, 27, -12, 32]
total = list(map(lambda x, y: x + y, the_first, the_second))
print(total)
print('=' * 50)

# Използване на `map()` в комбинация с `.join()`
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
digits_str = ', '.join(map(str, digits))
print(digits_str)
print('=' * 50)
