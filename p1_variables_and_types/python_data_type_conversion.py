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
print(float('  -2.5  '))   # -2.5 (игнорира водещите и следващите интервали)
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


