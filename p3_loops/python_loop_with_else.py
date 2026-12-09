numbers = [100, 3, 60, 99, 7, 15, 73, 81]
target = 7

for n in numbers:
    if n == target:
        print(f'The number {target} has been found.')
        break
else:
    print(f'The number {target} is not in the list.')

print('=' * 55)

MAX_ATTEMPTS = 3
attempt = 0
my_password = 'I think in Java!'

while attempt < MAX_ATTEMPTS:
    entered = input('Enter your password: ')
    attempt += 1
    if entered == my_password:
        print('Access is allowed.')
        break
else:
    print('Access is blocked: attempts are exhausted.')
