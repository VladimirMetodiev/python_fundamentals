def print_line():
    print('-' * 60)

# False за: 0, 0.0, 0j, '', [], (), {}, set(), None
print(bool(0))         # False
print(bool(0.0))       # False
print(bool(''))        # False
print(bool([]))        # False
print(bool(None))      # False
print(bool(set()))     # False

# True за всичко останало
print(bool(42))        # True
print(bool(-1))        # True
print(bool('Hello'))   # True
print(bool([1, 2]))    # True
print(bool(0.0001))    # True (защото не е точно 0)
print_line()


# От `str` към `int` с база по подразбиране 10
print(int('1024'))     # 1024
print(int('1010', 2))  # 10 (от бинарно число в десетично)
print(int('FF', 16))   # 255 (от шеснадесетично число в десетично)

# От `float` към `int` - функцията отрязва дробната част, а не закръгля
print(int(5.99))       # 5
print(int(-7.7))       # -7

# От булева стойност към `int`
print(int(True))       # 1
print(int(False))      # 0

# Подаването на `None` или празен низ хвърля грешка
# int('')              # ValueError
# int(None)            # TypeError
print_line()


# От `str` към `float`
print(float('3.14'))       # 3.14
print(float('   -2.5 '))   # -2.5 (игнорира водещите и следващите интервали)
print(float('+1.2e3'))     # 1200.0 (научен формат)
print(float('inf'))        # inf (безкрайност)
print(float('-inf'))       # -inf (минус безкрайност)
print(float('nan'))        # nan (not a number)

# От `int` към `float`
print(float(1024))         # 1024.0

# От булева стойност към `float`
print(float(True))         # 1.0
print(float(False))        # 0.0

# Подаването на `None` хвърля грешка
# float(None)              # TypeError
print_line()


# От две числа в комплексно число
print(complex(3, 4))          # (3+4j)

# От едно число в комплексно число
print(complex(5))             # (5+0j)

# От низ в комплексно число
print(complex('3+4j'))        # (3+4j)
print(complex('3.5-2.5j'))    # (3.5-2.5j)
print(complex('inf+infj'))    # (inf+infj)
print(complex('nan+0j'))      # (nan+0j)

# Подаването на `None` хвърля грешка
# complex(None)               # TypeError
print_line()


# От число в низ
print(str(121))                   # '121'
print(str(3.1415926536))          # '3.1415926536'
print(str(2+3j))                  # '(2+3j)'

# От колекция в низ
print(str([2, 4, 8, 16, 32]))     # '[2, 4, 8, 16, 32]'
print(str((2, 4, 8, 16, 32)))     # '(2, 4, 8, 16, 32)'
print(str({2, 4, 8, 16, 32}))     # '{32, 16, 2, 4, 8}'

# От речник в низ
print(str({'J': 1, 'K': 2}))      # '{'J': 1, 'K': 2}'

# От `None` в низ - НЕ хвърля грешка
print(str(None))                  # 'None'
print_line()


# От низ с кодировка в bytes
print(bytes('Hello', encoding='utf-8'))  # b'Hello'
print(bytes('Привет', encoding='utf-8')) # b'\xd0\x9f\xd1\x80\xd0\xb8\xd0\xb2\xd0\xb5\xd1\x82'
print(bytes('Hello', encoding='ascii'))  # b'Hello'

# От низ с "грешки при декодиране" в bytes
print(bytes('café', encoding='ascii', errors='ignore'))  # b'caf'
print(bytes('café', encoding='ascii', errors='replace')) # b'caf?'

# От списък с цели числа (0-255) в bytes
print(bytes([72, 101, 108, 108, 111])) # b'Hello'

# "Празен байт"
print(bytes())  # b''
print(bytes(8)) # b'\x00\x00\x00\x00\x00\x00\x00\x00' (запълва го с нули)
print_line()


# От низ с кодировка в bytearray
print(bytearray('Anna', encoding='utf-8'))               # bytearray(b'Anna')

# От списък с цели числа в bytearray
print(bytearray([86, 108, 97, 100, 105, 109, 105, 114])) # bytearray(b'Vladimir')
print_line()


# От низ в списък
print(list('Jawaharlal Nehru'))

# От кортеж в списък
print(list((1, 2, 3, 4, 5)))

# От речник в списък само с ключовете
print(list({"ALFA": 1, "BETA": 2}))

# От множество в списък
print(list({1, 2, 3, 4, 5, 6}))

# От генератор в списък
print(list(x**2 for x in range(5)))

# От итератор в списък
it = iter('Python')
print(list(it))

# От `range()` в списък
print(list(range(2, 10, 2)))
print_line()


# От низ в кортеж
print(tuple("Jeanne d'Arc"))

# От списък в кортеж
print(tuple([1, 2, 3]))

# От речник в кортеж
print(tuple({"ALFA": 1, "BETA": 2}))

# От множество в кортеж
print(tuple({1, 2, 3, 4}))

# От генератор в кортеж
print(tuple(j for j in "Борислав"))
print_line()


# От списък (с дубликати) в множество
print(set([1, 2, 2, 3, 3, 3, 4, 4, 4, 4]))

# От низ в множество
print(set('banana'))

# От кортеж в множество
print(set((1, 2, 2, 3, 4)))

# От речник в множество от ключовете
print(set({'ALFA': 1, 'BETA': 2}))
print_line()


# От списък с кортежи в речник (ключ-стойност)
print(dict([('Alexander', 5.5), ('Marina', 5.0), ('Silvia', 3.8)]))

# От два списъка + (zip)
keys = ['name', 'age', 'city']
values = ['Ралица', 27, 'София']
print(dict(zip(keys, values)))

# От ключове в речник със стойност по подразбиране 
print(dict.fromkeys(['1000-001', '1000-002', '1000-003', '1000-004'], 0))

# От ключове в речник без стойност по подразбиране
print(dict.fromkeys(['name', 'age']))
print_line()


print(hex(255))         # '0xff'
print(hex(1686))        # '0x696'
print(hex(0))           # '0x0'
print(hex(-35))         # '-0x23'
print(hex(10**18))      # '0xde0b6b3a7640000'

print(int('0xff', 16))  # 255
print_line()


print(oct(8))          # '0o10'
print(oct(64))         # '0o100'
print(oct(255))        # '0o377'
print(oct(0))          # '0o0'
print(oct(-10))        # '-0o12'

print(int('0o121', 8)) # 81
print_line()


print(bin(101))          # '0b1100101'
print(bin(1024))         # '0b10000000000'
print(bin(0))            # '0b0'
print(bin(1))            # '0b1'
print(bin(-1))           # '-0b1'

print(int('0b1111', 2))  # 15
print_line()


# От символ към Unicode
print(ord('A'))
print(ord('$'))
print(ord('€'))
print_line()


# От Unicode към символ
print(chr(65))
print(chr(128512))
print(chr(8364))
print_line()
