from decimal import Decimal

# От `Decimal` във `float`
decimal_number = Decimal('150000.50')
float_number = float(decimal_number)
print(f'Float: {float_number}') # 150000.5

# От `Decimal` в `int`
int_number = int(decimal_number)
print(f'Int: {int_number}') # 150000

# От `Decimal` в `str`
str_number = str(decimal_number)
print(f'String: {str_number}') # 150000.50
