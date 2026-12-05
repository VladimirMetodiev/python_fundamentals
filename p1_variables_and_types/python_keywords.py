import keyword
import sys

all_keywords = keyword.kwlist
count = len(all_keywords)

print('Python version: %s' % '.'.join(map(str, sys.version_info[:3])))
print('-' * 60)
print(f'Keywords count: {count}')
print('-' * 60)
print(all_keywords)
