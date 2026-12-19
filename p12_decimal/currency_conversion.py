from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
import sys

def convert_currency(amount: str, from_currency: str, to_currency: str, exchange_rates: dict[str, str]) -> dict[str, Decimal]:
    if not amount or amount.isspace():
        raise ValueError('The amount cannot be empty.')
    
    try:
        value = Decimal(amount)

        if value < Decimal('0'):
            raise ValueError('The amount of money must be positive.')

        from_currency = from_currency.upper()
        to_currency = to_currency.upper()

        if from_currency not in exchange_rates and from_currency != 'BGN':
            raise ValueError(f'Unknown currency: {from_currency}')

        if to_currency not in exchange_rates and to_currency != 'BGN':
            raise ValueError(f'Unknown currency: {to_currency}')

        if from_currency != 'BGN':
            amount_in_bgn = value * Decimal(exchange_rates[from_currency])
        else:
            amount_in_bgn = value

        if to_currency != 'BGN':
            final_amount = amount_in_bgn / Decimal(exchange_rates[to_currency])
        else:
            final_amount = amount_in_bgn
    except InvalidOperation:
            raise ValueError('Invalid numeric input.')
    
    return {
        'currency': to_currency, 
        'final_amount': final_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    }

bgn_exchange_rates = {
    'EUR': '1.95583',
    'USD': '1.75838',
    'GBP': '2.21553',
    'CHF': '2.06172',
}

try:
    amount = input('Enter an amount to convert: ')
    from_currency = input('From currency: ')
    to_currency = input('To currency: ')
    result = convert_currency(amount, from_currency, to_currency, bgn_exchange_rates)
    print(f'{result['final_amount']} {result['currency']}')
except ValueError as e:
    print(f'Error: {e}', file=sys.stderr)





# БЕЛЕЖКИ ПО ЗАДАЧАТА:

# `if not amount:` е вярно за '', None, 0, [], {}
# Обаче `if not amount:` не е вярно за ' '
