import sys
import time

# Методът `sys.stdout.write()`, за разлика от `print()` в края не добавя автоматично 
# нов ред `\n` и приема само низове.
sys.stdout.write('Enter your name: ')

# Без `.flush()` текстът най-вероятно няма да се появи веднага - преди въвеждането на име.
sys.stdout.flush()

name = sys.stdin.readline().strip()
sys.stdout.write(f'Hi {name}!\n') # При добавянето на нов ред `\n` текта се отпечатва веднага.
sys.stdout.write(f'{'=' * 30}\n')

sys.stdout.write('Loading: ')

for j in range(1, 6):
    time.sleep(0.5)
    sys.stdout.write(f'{j} ')
    sys.stdout.flush()

sys.stdout.write('Finish\n')
