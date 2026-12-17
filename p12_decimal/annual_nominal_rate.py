import sys
from decimal import Decimal, getcontext, ROUND_HALF_UP

getcontext().prec = 28

def compound_interest(principal, annual_rate, years, compounds_per_year):
    p = Decimal(principal)
    r = Decimal(annual_rate) / Decimal('100')
    t = Decimal(years)
    n = Decimal(compounds_per_year)
    total_amount = p * (Decimal(1) + r / n) ** (t * n)
    interest = total_amount - p
    return {'principal': p,
            'interest': interest.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
            'total_amount': total_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    }

principal = input('Enter amount: ')
annual_rate = input('Enter annual rate: ')
years = input('Enter years: ')
compounds_per_year = input('Enter compounds per year: ')
result = compound_interest(principal, annual_rate, years, compounds_per_year)
print(f'Principal: {result['principal']} BGN')
print(f'Interest: {result['interest']} BGN')
print(f'Total amount: {result['total_amount']} BGN')
