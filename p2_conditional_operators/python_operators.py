def print_line():
    print('=' * 38)


# Аритметични оператори
print(5 + 17) # 22
print(7.5 - 2.25) # 5.25
print(6 * 5) # 30
print(12.6 / 2.0) # 6.3
print(12.6 // 2) # 6
print(7 % 5) # 2
print(7 ** 2) # 49
print_line()


# Оператори за присвояване
number = 7.5
print(number) # 7.5
number += 7.5
print(number) # 15.0
number -= 5
print(number) # 10.0
number *= 4.8
print(number) # 48.0
number /= 2
print(number) # 24.0
number //= 5
print(number) # 4.0
number %= 3
print(number) # 1.0
number **= 0
print(number) # 1.0
print_line()


# Оператори за сравнение
invoice_amount = 15000
payment_amount = 15000

if invoice_amount == payment_amount:
    print('The invoice is fully paid')

expected_revenue = 220850
actual_revenue = 185600

if actual_revenue != expected_revenue:
    deviation = actual_revenue - expected_revenue
    print(f'Deviation: {deviation}')

revenue = 165140
threshold = 100000

if revenue > threshold:
    print('The revenue exceeds the audit threshold')

expense_ratio = 0.75
max_ratio = 0.80

if expense_ratio < max_ratio:
    print('The expenses are within the allowed limits')

profit_margin = 26.25
target_margin = 25.0

if profit_margin >= target_margin:
    print('The profitability target has been achieved')

days_overdue = 30
max_days = 30

if days_overdue <= max_days:
    print('The invoice is still within the allowed period')

# Python позволява вериги от сравнения

if 100000 <= revenue <= 200000:
    print('The revenues are in the target range')
print_line()


# Логически оператори: `and`, `or`, `not`

# Приоритетът им е:
# 1. `not`
# 2. `and`
# 3. `or`

# Операторите `and` и `or` използват кратко оценяване (short-circuit evaluation)
# Ако при използването на оператора `and`, първият израз се оцени като `False`, 
# останалите изрази не се оценяват.
# Ако при използването на оператора `or`, първият израз се оцени като `True`, 
# останалите изрази не се оценяват.

# Логическо "И"
invoice = 150000
is_audited = True

if invoice > 100000 and is_audited:
    print('The invoice requires approval from the finance director')

# Логическо "ИЛИ"
payment_method = 'credit_card'
amount = 5000

if payment_method == 'credit_card' or amount > 10000:
    print('Additional verification is required')

# Логическо "НЕ"
is_paid = False

if not is_paid:
    print("The invoice hasn't been paid")
print_line()


# Оператори за принадлежност
print('iterator' in 'iterator pattern') # True
print('intelligence' not in 'Knowing yourself is the beginning of all wisdom.') # True

print(5 in (1, 2, 3, 4, 5)) # True
print('Fortran' not in ['Python', 'C', 'Java', 'C++', 'C#']) # True

student = {'name': 'Радослав', 'grade': 5.85}
print('name' in student) # True
print('Радослав' in student.values()) # True
print('temperature' not in student) # True

vowels = {'a', 'e', 'i', 'o', 'u'}
print('i' in vowels) # True
print('a' not in vowels) # False
print_line()


# Оператори за идентичност
a = b = 10
c = 15
d = -20
e = [2, 4, 8, 16]
f = [2, 4, 8, 16]

print(a is b) # True
print(a is c) # False
print(a is not b) # False
print(d is not b) # True
print(e is not f) # True (два различни обекта в паметта)
print(e == f) # True (обекти с еднакви стойности)
print_line()


# Побитови оператори
print(5 & 3)
print(5 | 3)
print(5 ^ 3)
print(~5)
print(5 << 1)
print(5 >> 1)
print_line()


