if (name := input('What is your name? ')) != '':
    print(f'Hi, {name}.')

print(f'Name: {name}')

print('=' * 36)

while (data := input().lower()) != 'end':
    print(data.upper())

print(f'Last assigned value of `data`: {data}')

print('=' * 36)

source = [-6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6]
positive_numbers = [k for j in source if (k := abs(j)) > 3]
print(positive_numbers) # [6, 5, 4, 4, 5, 6]

# x := 5 # SyntaxError: invalid syntax
