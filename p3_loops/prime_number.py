def is_prime(num):
    if num < 2:
        return False

    for j in range(2, int(num ** 0.5) + 1):
        if num % j == 0:
            return False
    else:
        return True

try:
    num = int(input('Enter an integer: '))
    print(f'The number {num} is {'prime.' if is_prime(num) == True else 'not prime.'}')
except ValueError:
    print('This is not an integer!')
