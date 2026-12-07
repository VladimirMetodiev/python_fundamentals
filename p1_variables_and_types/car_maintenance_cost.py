service = float(input('The cost of maintenance: '))
fuel = float(input('The cost of fuel: '))
tax = float(input('Taxes and duties: '))
tuning = float(input('The cost of the tuning: '))
insurance = float(input('The cost of insurance: '))

total = service + fuel + tax + tuning + insurance

print(f'{total:.2f} lv.')
