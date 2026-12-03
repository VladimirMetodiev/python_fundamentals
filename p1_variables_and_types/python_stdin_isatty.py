import sys

if sys.stdin.isatty():
    print('Terminal input')
else:
    print('The data is read from a file')

fd = sys.stdin.fileno()
print(f'File descriptor: {fd}') # 0
