import sys
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

RATE = '0.2'

def calculate_vat(amount_str, vat_rate_str=RATE):
    try:
        amount = Decimal(amount_str)
        vat_rate = Decimal(vat_rate_str)
    except InvalidOperation:
        raise ValueError('Invalid numeric input.')
    
    if amount <= 0:
        raise ValueError('Amount must be positive.')

    if vat_rate < 0:
        raise ValueError('VAT rate must be positive.')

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
    print(f"Amount without VAT: {result['amount']:.2f} BGN")
    print(f"VAT rate: {(result['vat_rate'] * 100):.2f}%")
    print(f"VAT amount: {result['vat_amount']} BGN")
    print(f"Total amount with VAT: {result['total']} BGN")
except ValueError as e:
    print(f'Error: {e}', file=sys.stderr)
