import sys
from decimal import Decimal, ROUND_HALF_UP

RATE = '0.2'

def calculate_vat(amount_str, vat_rate_str=RATE):
    amount = Decimal(amount_str)
    vat_rate = Decimal(vat_rate_str)

    vat_amount = amount * vat_rate
    vat_amount_rounded = vat_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    total_with_vat = amount + vat_amount_rounded

    return {
        'amount': amount, 
        'vat_rate': vat_rate, 
        'vat_amount': vat_amount_rounded, 
        'total': total_with_vat
    }

try:
    amount_data = input('Enter amount: ')
    result = calculate_vat(amount_data)
    print(f'Amount without VAT: {result['amount']:.2f} BGN')
    print(f'VAT rate: {(result['vat_rate'] * 100):.2f}%')
    print(f'VAT amount: {result['vat_amount']} BGN')
    print(f'Total amount with VAT: {result['total']} BGN')
except ValueError:
    print('This is not a number.', file=sys.stderr)
