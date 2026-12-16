from decimal import Decimal

# Модулът `decimal` предоставя типът `Decimal`, чрез който се съхраняват 
# и обработват реални числа с много висока точност.

# Правилното инициализиране на инстанцията на `Decimal` изисква, като аргумент 
# да бъде подадена стойност от тип `str`. Като алтернатива аргументът може да 
# бъде от тип `int`. Обаче, ако подам като аргумент, стойност от типа `float`, 
# може да се получи неточност.

def print_line():
    print('=' * 75)

wrong = Decimal(0.1) # 0.1000000000000000055511151231257827021181583404541015625
print(f'Wrong: {wrong}')

correct = Decimal('0.1') # 0.1
print(f'Correct: {correct}')

correct = Decimal(1000) # 1000
print(f'Correct: {correct}')
print_line()

# Създаване на инстанции на `Decimal`

# От `int`
decimal_number = Decimal(543867)
print(decimal_number)

# От `str`
decimal_number_1 = Decimal('5.75')
print(decimal_number_1)

decimal_number_2 = Decimal('-150.85')
print(decimal_number_2)

decimal_number_3 = Decimal('0.00005')
print(decimal_number_3)

# От `tuple` - (знак, (цифри), експонента)
# (1, (1, 5, 0, 6, 0, 0, 2, 8), -2) = -150600.28
# Първата цифра може да бъде 1 (минус) и 0 (плюс)
decimal_number_4 = Decimal((1, (1, 5, 0, 6, 0, 0, 2, 8), -2))
print(decimal_number_4)

decimal_number_5 = Decimal((0, (6, 8, 0, 2, 8, 8, 5, 6, 4), -5))
print(decimal_number_5)

decimal_number_6 = decimal_number_1 + decimal_number_2
print(decimal_number_6)
print_line()

# Специални стойности
decimal_number_7 = Decimal('Infinity')
print(decimal_number_7)
decimal_number_8 = Decimal('-Infinity')
print(decimal_number_8)
decimal_number_9 = Decimal('NaN')
print(decimal_number_9)
print_line()

# Аритметични операции с `Decimal`

revenue_1 = Decimal('105260.25')
revenue_2 = Decimal('45700.50')
expenses = Decimal('120000.75')
vat_rate = Decimal('0.20')

# Събиране
revenue = revenue_1 + revenue_2
print(f'Revenue: {revenue:.2f}')

# Изваждане
gross_profit = revenue - expenses
print(f'Gross profit: {gross_profit:.2f}')

# Умножение
vat_amount = revenue * vat_rate
print(f'VAT amount: {vat_amount:.2f}')

# Деление
net_revenue = revenue / Decimal('1.20')
print(f'Net revenue: {net_revenue:.2f}')

# Степенуване
principal = Decimal('10000')
rate = Decimal('1.05')
years = 3
future_value = principal * rate ** years
print(f'Future value: {future_value:.2f}')

# Целочислено деление
total_budget = Decimal('150000')
employees = Decimal('7')
per_employee = total_budget // employees
print(f'Per employee: {per_employee}')

# Остатък
remainder = total_budget % employees
print(f'Remainder: {remainder}')
print_line()
