import sys

def divide(x, y):
    if y == 0:
        print('Error: You cannot divide by zero', file=sys.stderr)
        return None
    return x / y

x = float(input())
y = float(input())

print(divide(x, y))

print('=' * 50)

try:
    number = int('invalid number')
except ValueError:
    sys.stderr.write('Error: invalid number\n')

print('=' * 50)

try:
    with open('missing_file.txt', 'r') as f:
        data = f.read()
except FileNotFoundError as e:
    print(f'The file was not found ({e.filename})', file=sys.stderr)
    sys.exit(1)
