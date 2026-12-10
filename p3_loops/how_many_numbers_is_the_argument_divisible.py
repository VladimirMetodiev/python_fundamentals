import sys

def count_numbers(num):
    counter = 0
    for j in range(10, 100):
        if num % j == 0:
            counter += 1
    return counter

try:
    while True:
        num = int(input('Enter an integer from 1 to 1000:\n'))
        if 1 <= num <= 1000:
            print(count_numbers(num))
            break
        else:
            print('Number must be between 1 and 1000.')
except ValueError:
    print('Invalid number', file=sys.stderr)



# На входа получаваме цяло положително число в диапазона [1, 1000].
# На колко двуцифрени числа [10, 99] се дели числото?



# Тестове

# 5
# 0

# 100
# 4

# 777
# 2

# 990
# 12
