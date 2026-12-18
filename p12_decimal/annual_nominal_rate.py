import sys
from decimal import Decimal, InvalidOperation, getcontext, ROUND_HALF_UP

getcontext().prec = 28

def compound_interest(principal, annual_rate, years, compounds_per_year):
    try:
        p = Decimal(principal)
        r = Decimal(annual_rate) / Decimal('100')
        t = Decimal(years)
        n = Decimal(compounds_per_year)

        if p <= 0:
            raise ValueError('Principal must be positive.')

        if r < 0:
            raise ValueError('Annual rate must be positive.')

        if t <= 0:
            raise ValueError('Years must be positive.')

        if n <= 0:
            raise ValueError('Compounds per year must be positive.')

        total_amount = p * (Decimal(1) + r / n) ** (t * n)
        interest = total_amount - p
    except InvalidOperation:
        raise ValueError('Invalid numeric input.')

    return {'principal': p.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
            'interest': interest.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
            'total_amount': total_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    }

try:
    principal = input('Enter amount: ')
    annual_rate = input('Enter annual rate: ')
    years = input('Enter years: ')
    compounds_per_year = input('Enter compounds per year: ')
    result = compound_interest(principal, annual_rate, years, compounds_per_year)
    print(f"Principal: {result['principal']} BGN")
    print(f"Interest: {result['interest']} BGN")
    print(f"Total amount: {result['total_amount']} BGN")
except ValueError as e:
    print(f'Error: {e}', file=sys.stderr)
    sys.exit(1)



# A = P*(1+r/n)^(n*t)

# A - обща стойност
# P - главница
# r - годишен лихвен процент
# t - срок на олихвяване в години
# n - брой начислявания на лихва през годината (n >= 1)

# `https://bogleheads-bg.org/dict/compounding/`
# `https://www.investopedia.com/terms/c/compoundinterest.asp`
