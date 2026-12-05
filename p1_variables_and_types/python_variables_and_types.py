# ПРИНЦИПНА СХЕМА НА ПРИСВОЯВАНЕ НА СТОЙНОСТ НА ПРОМЕНЛИВА
# <идентификатор> = <стойност>

# Мога да получа типът на данните чрез функцията `type()`

def print_line():
    print('=' * 50)

user_name = 'Anastasia'
print(type(user_name))    # <class 'str'>
user_age = 25
print(type(user_age))     # <class 'int'>
is_active = True
print(type(is_active))    # <class 'bool'>
bank_account = 6825.5
print(type(bank_account)) # <class 'float'>
print_line()

# Тип `int`
zero = 0
employees_count = 105
transaction_id = 78346572864437268125
negative_value = -1000

print(zero)
print(employees_count)
print(transaction_id)
print(negative_value)
print_line()

# Тип `float`
revenue = 256780.65
vat_rate = 0.2
exchange_rate = 1.95583

vat_amount = revenue * vat_rate
net_revenue = revenue - vat_amount

print(f'Revenue: {revenue} lv.')
print(f'VAT amount: {vat_amount:.2f} lv.')
print(f'Net revenue: {net_revenue:.2f} lv.')
print_line()

# Тип `complex`
c = 3 + 4j
print(c.real)             # 3.0
print(c.imag)             # 4.0
print(c.conjugate())      # (3-4j)
print_line()

# Тип `str`
company_name = 'Success Corp'
print(company_name)
invoice_number = 'INV-2024-001'
print(invoice_number)
description = 'Invoice for consulting services'
print(description)

# Конкатенация (свързване)
full_invoice = invoice_number + ': ' + description
print(full_invoice)

# Методи на `str`
print(company_name.upper())                    # SUCCESS CORP
print(company_name.lower())                    # success corp
print(len(company_name))                       # 12 (дължина на низа)
print(company_name.replace('Corp', 'Ltd'))     # Success Ltd
print_line()

# Тип `bool`
is_paid = True
print(is_paid)
is_overdue = False
print(is_overdue)
has_discount = 105000 > 100000
print(has_discount)       # True

if is_paid and not is_overdue:
    print('The invoice was paid on time')

# Преобразуване към `bool`
print(bool(0))            # False
print(bool(1))            # True
print(bool(''))           # False
print(bool('Text'))       # True
print(bool(None))         # False
print_line()

# Тип `ellipsis`
print(type(...))          # <class 'ellipsis'>
print_line()

# Тип `bytes`
data = b'Hello'
print(data[0])
print_line()

# Тип `bytearray`
arr = bytearray(b'Hello')
print(arr)
arr[0] = 65
print(arr)
print_line()

# Тип `NoneType`
result = None

if result is None:
    print('No result')
print_line()

# Тип `function`
def say_hello():
    return 'Hello!'

def get_greeting():
    return say_hello # Връщам самата функция, а не резултата от извикването ѝ

func = get_greeting()

print(func())     # Извиквам функцията, която върнах, за да получа резултата
print(type(func)) # <class 'function'>
print_line()
