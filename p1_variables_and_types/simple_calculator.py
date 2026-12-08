import sys

while True:
    operation = input('Enter `+`, `-`, `*`, `/` or `end`: ').lower()

    if operation == 'end':
        break

    if operation not in ['+', '-', '*', '/']:
        continue

    try:
        operand_1 = float(input('Enter the first number: '))
        operand_2 = float(input('Enter the second number: '))
    except:
        print('Invalid number', file=sys.stderr)
        continue

    if operation == '+':
        print(operand_1 + operand_2)
    elif operation == '-':
        print(operand_1 - operand_2)
    elif operation == '*':
        print(operand_1 * operand_2)
    elif operation == '/':
        try:
            print(operand_1 / operand_2)
        except ZeroDivisionError:
            print('You cannot divide by zero', file=sys.stderr)
