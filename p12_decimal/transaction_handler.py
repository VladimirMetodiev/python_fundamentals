from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
import sys

def process_transactions(transactions):
    if not transactions:
        return None

    amount_decimal = Decimal('0')
    balance = Decimal('0')
    transactions_list = []

    for tr_id, amount in enumerate(transactions, start=1):
        if amount == ' ' or amount == '':
            continue
        try:
            if isinstance(amount, str):
                amount_decimal = Decimal(amount).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            else:
                amount_decimal = Decimal(str(amount)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            balance += amount_decimal
            transactions_list.append({
                'tr_id': tr_id,
                'amount': amount_decimal,
                'balance': balance
            })
        except InvalidOperation:
                raise ValueError('Invalid numeric input.')

    return {
        'transactions': transactions_list,
        'final_balance': balance
    }

if __name__ == '__main__':
    try:
        transactions = [j for j in input().split(',')]
        result = process_transactions(transactions)
        if result is not None:
            print(f"Final balance: {result['final_balance']}")
            print('=' * 30)
            for tr in result['transactions']:
                print(f"ID: {tr['tr_id']} | amount == {tr['amount']:>12} | current balance == {tr['balance']:>12}")
        else:
            print('There are not any transactions.')
    except ValueError as e:
        print(f'Error: {e}', file=sys.stderr)





# 5,105,88,222,480
# 1500,45.28,-280,649.99,-389.89,3200,-325.45,875.5
# 450,98.5, ,600,-375.55,,298.99,-28.45, ,200,
# 100000,-28500,5680000,2355500,9000,-280670,3800000
