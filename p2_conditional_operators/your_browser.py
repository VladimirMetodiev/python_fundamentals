import sys

browsers = ['wrong number', 'Google Chrome', 'Safari', 'Microsoft Edge', 'Firefox', 'Opera', 'Brave', 'an other browser']

def print_browsers():
    for j in range(1, len(browsers)):
        sys.stdout.write(f'{j} - {browsers[j]}\n')

sys.stdout.write('Select your browser:\n')
print_browsers()

browser_number = 0

while True:
    try:
        browser_number = int(input())
        break
    except ValueError:
        sys.stderr.write('Error: This is not an integer.\n')
        sys.stderr.write('Please, select your browser:\n')
        print_browsers()

if browser_number in [1, 2, 3, 4, 5, 6]:
    print(f'You are using {browsers[browser_number]}.')
elif browser_number == 7:
    print(f'You are using {browsers[browser_number]}.')
else:
    print(f'You typed the {browsers[0]}.')
