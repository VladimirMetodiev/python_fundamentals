import time

# Параметри със стойности по подразбиране на функцията `print()`
# print(*args, sep=' ', end='\n', file=None, flush=False)

def print_line():
    print('-' * 50)

print(256)
print_line()

name = 'Siddhartha Gautama'
print(name)
print_line()

int_list = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
print(int_list)
print_line()

# `*args` позволява подаването на произволен брой аргументи, 
# по подразбиране се отпечатват разделени с интервал
print('Q1:', 1560000, 'Q2:', 1200000, 'Q3:', 1680000, 'Q4:', 1900000)
print_line()

# Параметърът `sep` позволява указването на различни сепаратори
print(2, 4, 8, 16, 32, sep=', ')
print_line()

print('Steve Jobs', 'Steve Wozniak', 'Ronald Wayne', sep=' | ')
print_line()

print(1976, 4, 1, sep='-')
print_line()

# Параметърът `end` указва какво се поставя в края на изхода/реда. По подразбиране е нов ред - `\n`
print('Revenue:', 150000, end=' | ')
print('Expenses:', 85000)
print_line()

print('A', end='')
print('p', end='')
print('p', end='')
print('l', end='')
print('e', end='\n')
print_line()

# Изход във файл

with open('income_and_expense_report.txt', 'w', encoding='utf-8') as report:
    print('Monthly Financial Report - September 2018', file=report)
    print('Revenue: 1845388 BGN', file=report)
    print('Expenses: 1162780 BGN', file=report)

# Отпечатване на резултата от функция

def calculate_margin(profit, revenue):
    return (profit / revenue) * 100

print(calculate_margin(12500, 20000))
print_line()

# flush контролира дали изходният буфер ще бъде изпразнен веднага

for quarter in ['Q1', 'Q2', 'Q3', 'Q4']:
    print(f'Processing {quarter}...', end=' ')
    time.sleep(1)
print()

for quarter in ['Q1', 'Q2', 'Q3', 'Q4']:
    print(f'Processing {quarter}...', end=' ', flush=True)
    time.sleep(1)
print()
print_line()
