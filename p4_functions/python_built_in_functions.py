import io
import sys

# Вградените функции (Built-in Functions) в Python са функции, които са готови за употреба, 
# още със стартирането на интерпретатора. Тези функции не е нужно да бъдат импортирани, защото 
# те са част от езика.

# `https://docs.python.org/3/builtins/functions.html`

def print_line():
    print('=' * 68)

# Функции за вход и изход

source_1 = 'All wealth is the product of labor.'
sys.stdin = io.StringIO(source_1)

str_list = input() # Input
print(str_list) # Output

source_2 = '2,4,8,16,32,64,128,256,512,1024'
sys.stdin = io.StringIO(source_2)

print(2015, 12, 24, sep='-', end='') # Output
print(f' 18:30') # Output

try:
    int_list = [int(n) for n in input().split(',')] # Input
    print(int_list) # Output
except ValueError:
    print('This is not a number!', file=sys.stderr) # Output
print_line()


# Преобразуване на типове

# Преобразуване в низ
print(str(1024))
print(str(2.71828182845904523536028747135))
print(str([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(str({'Java': 1995, 'Kotlin': 2011}))
print_line()

# Преобразуване в `int`

print(int('775'))
print(int('1111100111', 2))
print(int('1511', 8))
print(int('8000', 16))
print(int(3.14))
print_line()

# Преобразуване във `float`

print(float('95.78262'))
print(float(101))
print(float(True))   # 1.0
print(float(False))  # 0.0
print_line()

# Преобразуване в логически тип - `bool`

# False
print(bool(0))         # False
print(bool(0.0))       # False
print(bool(''))        # False
print(bool([]))        # False
print(bool(None))      # False
print(bool(list()))    # False
print(bool(set()))     # False

# True
print(bool(555))       # True
print(bool(-555))      # True
print(bool('future'))  # True
print(bool([2, 4, 8])) # True
print(bool(0.000005))  # True
print_line()

# Преобразуване в списък - `list`

print(list('Lee Kuan Yew'))
print(list((11, 12, 13, 14, 15, 16, 17, 18, 19)))
print(list({'C': 1972, 'C++': 1985}))
print(list({10, 20, 30, 40, 50}))
print_line()

# Преобразуване в кортеж - `tuple`

print(tuple('Maria Salomea Sklodowska'))
print(tuple([15, 25, 35, 45, 55]))
print(tuple({'Go': 2012, 'Rust': 2015}))
print(tuple({301, 302, 303, 304, 305, 306, 307}))
print_line()

# Преобразуване в множество - `set`

print(set([1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]))
print(set('macaco'))
print(set((1, 2, 2, 2, 3, 4, 4, 5)))
print(set({'FORTRAN': 1957, 'Pascal': 1970}))
print_line()

# Преобразуване в речник - `dict`

print(dict([('Magnus Carlsen', 2804), ('Fabiano Caruana', 2792), ('Hikaru Nakamura', 2792)]))

keys = ['name', 'age', 'city']
values = ['Тервел', 21, 'Варна']
print(dict(zip(keys, values)))
print_line()


# Функцията `range(start, end, step)`

print(list(range(10)))
print(list(range(1, 11)))
print(list(range(2, 11, 2)))
print_line()


# Математически функции

# `abs(number)` - абсолютна стойност
print(abs(-10))
print(abs(10))
print_line()

# `round()` - закръгля число
print(round(3.14159, 2))
print(round(8.5))
print(round(1.7))
print(round(1.2))
print_line()

# `min()` - намира най-малкия елемент
print(min(11, 2, 41, 19, 66))
print(min([20, 10, 30, 0, 40])) 
print(min('Anna', 'Alexandra', 'Anastasia', 'Andrea'))
print_line()

# `max()` - намира най-големия елемент
print(max(20, 50, 30, 70, 10))
print(max([-1, 0, -5, -3, -10]))
print(max('Valentin', 'Vladimir', 'Vasil', 'Victor'))
print_line()

# `sum()` - сумира елементите
print(sum([100, -200, 30, -10, 500]))
print(sum([14, 15, 16], 10)) # по подразбиране е sum(iterable, start=0) - в случая е 45 + 10
print_line()

# `pow()` - повдигане на степен
print(pow(2, 0))
print(pow(2, 1))
print(pow(2, 2))
print(pow(2, 3))
print(pow(2, 4))
print_line()

# `divmod()` - върща часното от целочислено деление и остатъка
print(divmod(15, 6)) # (2, 3)
print_line()


# Обработване на колекции и итериране

# `len()` - връща дължина/брой на елементите
print(len([21, 22, 23, 24]))
print(len('calibrate'))
print(len({'Кубрат': 635, 'Аспарух': 681, 'Тервел': 700}))
print_line()

# `enumerate(iterable, start=0)` - връща индекса и стойността на всеки елемент
for index, value in enumerate(['Merveus', 'Childeric', 'Clovis', 'Theuderich']):
    print(index, value)
print_line()

# `zip(*iterables)` - комбинира елементи от няколко колекции по индекс
names = ['Pepin le Bref', 'Charlemannes', 'Louis le Pieux', 'Lothaire', 'Charles le Chauve']
years = [751, 768, 814, 843, 843]
print(list(zip(names, years)))
print_line()

# `list.sort(key=None, reverse=False)` - сортира списъка и връща `None`
num_list = [8, 3, 5, 1, 6, 0, 9, 7, 2, 4]
num_list.sort()
print(num_list)
print_line()

# `sorted(iterable, key=None, reverse=False)` - сортира списъка и връща нов списък
print(sorted([500, 300, 100, 200, 400]))
print(sorted([11, 12, 13, 14, 15], reverse=True))
print(sorted('DQAVLWRFHNGTUXYJSBMEZOCIKP'))
print_line()

# `reversed(sequence)` - итерира елементите в обратен ред (не ги подрежда)
print(list(reversed([8, 1, 9, 10, 2, 4, 5, 8, 7, 3, 6])))
print_line()

# `filter(function, iterable)` - филтрира елементите, които отговарят на условието
print(list(filter(lambda x: x > 2, [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5])))
print_line()

# `map(function, iterable)` - прилага функция към всеки елемент от колекцията
print(list(map(chr, [97, 98, 99, 100, 101])))
print_line()

# `any(iterable)` - връща True ако поне един елемент от колекцията е True
print(any([False, False, True]))
print(any([False, False, False]))
print_line()

# `all(iterable)` - връща True ако всички елементи от колекцията са True
print(all([True, True, True]))
print(all([True, False, True]))
print_line()


# Информация и метаданни

# `type(object)` - връща типът на обекта
print(type(111))
print(type(5.5))
print(type(True))
print(type('To fill the world with emotion, through the power of creativity and technology.'))
print(type({2, 4, 8, 16}))
print_line()

# `id(object)` - връща уникалния идентификатор на обекта
print(f'ID: {id([-2147483648, 2147483647])}')
print_line()

# `dir(object)` - връща списък с имената на атрибутите и методите на обекта
print(dir([-9223372036854775808, 9223372036854775807]))
print_line()

# `help(object)` - показва документацията за обекта
print(help(len)) # Return the number of items in a container.
print_line()

# `vars()` - връща атрибутът `__dict__` на подаден обект, който 
# съдържа всички негови променливи и атрибути, които могат да се променят.

# _Бележка: `vars()` работи само с обекти, които притежават атрибута `__dict__`, 
# ако бъде използвана за обект, който няма атрибута `__dict__` ще бъде хвърлена 
# грешка - `TypeError`._

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

vladimirs_car = Car('Toyota', 'Corolla', 2018)
print(vars(vladimirs_car))
print_line()


# Изпълнение на код

# `eval(expression)` - изчислява израз написан като низ
print(eval('(52 + 48) / 4'))
print(eval('len([2, 4, 6, 8, 10, 12])'))
print_line()

# `exec(object)` - изпълнява код написан като низ
code = 'x = 5\ny = 6\nprint(x * y)'
exec(code)
print_line()


# Работа с файлове

# open(file, mode='r') - отваря файл
f = open('plato_quotes.txt', 'w')
f.write('The measure of a man is what he does with power.')
f.close()
print_line()


# Проверка на инстанции и информация за класове

# `isinstance(object, classinfo)` - проверява дали обектът е инстанция на даден клас
print(isinstance(5, int))
print(isinstance('Richard Sorge', str))
print(isinstance([101, 102, 103, 104, 105], (list, dict)))
print_line()

# `issubclass(cls, classinfo)` - проверява дали класът е подклас на друг клас
print(issubclass(bool, int)) # True - в Python `bool` е подклас на `int`
print_line()

# `callable(object)` - връща True, ако обекта може да се извика (т.е. ако е функция или клас)
print(callable(print))
print(callable(sorted))
print(callable([3, 9, 27]))
print(callable(81))
print_line()


# Функциите `ord()` и `chr()`
# `ord()` - превръща Unicode в int
# `chr()` - превръща int в Unicode

print(ord('A'))
print(chr(65))
print_line()


# Функцията `hash(object)` - връща хеш стойността на обекта
print(hash('Valeria'))
print_line()


# Функцията `object()` - създава инстанция от тип object - използва се за уникален маркер
obj = object()
print(type(obj))

_MISSING = object() # създавам уникален маркер

def process_data(data=_MISSING):
    if data is _MISSING:
        print('No data has been provided.')
    elif data is None:
        print('None value was provided.')
    else:
        print(f'Processing: {data}')

process_data()
process_data(None)
process_data(5)
print_line()
