from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_DOWN, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN

# ПРИНЦИПНА СХЕМА:
# Decimal.quantize(exp, rounding=None, context=None)

# exp - Decimal стойност, която задава желатана точност
# rounding - начин на закръгляне
# context - задава прецизността и правилата на закръгляне

value = Decimal('1024.5555')

print(value.quantize(Decimal('0.001'))) # закръгляне до 3 знак след десетичната точка
print(value.quantize(Decimal('0.01')))  # закръгляне до 2 знак след десетичната точка
print(value.quantize(Decimal('1')))     # закръгляне до цели числа
print('=' * 35)

# Начини на закръгляне

value = Decimal('1024.55')

# Закръгляне нагоре
rounded_up = value.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
print(f'ROUND_HALF_UP: {rounded_up}') # 1024.6

# Закръгляне надолу
rounded_down = value.quantize(Decimal('0.1'), rounding=ROUND_HALF_DOWN)
print(f'ROUND_HALF_DOWN: {rounded_down}') # 1024.5

# Закръгляне към по-голямо (ceiling)
ceiling = value.quantize(Decimal('1'), rounding=ROUND_CEILING)
print(f'ROUND_CEILING: {ceiling}') # 1025

# Закръгляне към по-малко (floor)
floor = value.quantize(Decimal('1'), rounding=ROUND_FLOOR)
print(f'ROUND_FLOOR: {floor}') # 1024

# Закръгля към четно число
amount_1 = Decimal('5.555')
even = amount_1.quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)
print(f'ROUND_HALF_EVEN: {even}') # 5.56

amount_2 = Decimal('5.545')
even = amount_2.quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)
print(f'ROUND_HALF_EVEN: {even}') # 5.54
print('=' * 35)
