import builtins
import sys

all_builtins = dir(builtins)
count = len(all_builtins)

print('Python version: %s' % '.'.join(map(str, sys.version_info[:3])))
print('-' * 60)
print(f'Built-in names count: {count}')
print('-' * 60)
print(all_builtins)
