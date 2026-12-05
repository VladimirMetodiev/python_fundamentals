import sys
import time

# Методът `sys.stdout.write()` "пише" низ в стандартния изход. Приема като аргумент само низове и 
# в края не добавя автоматично нов ред - `\n`, за разлика от `print()`. Връща броя на написаните символи.
sys.stdout.write('Enter your name: ')

# Без `.flush()` текстът най-вероятно няма да се появи веднага - преди въвеждането на име.
sys.stdout.flush()

name = sys.stdin.readline().strip()
symbols = sys.stdout.write(f'Hi {name}!\n') # При добавянето на нов ред `\n` текта се отпечатва веднага.
sys.stdout.write(f'Written characters: {symbols}\n')
sys.stdout.write(f'{'=' * 30}\n')

sys.stdout.write('Loading: ')

for j in range(1, 6):
    time.sleep(0.5)
    sys.stdout.write(f'{j} ')
    sys.stdout.flush()

sys.stdout.write('Finish\n')
sys.stdout.write(f'{'=' * 30}\n')

# Методът `.writelines()` "пише" списък от низове без добавяне на нови редове.
languages = ['Java\n', 'JavaScript\n', 'Python\n', 'C++\n', 'C#\n']
sys.stdout.writelines(languages)
sys.stdout.write(f'{'=' * 30}\n')

# Методът `.close()` затваря потока
sys.stdout.close() # След изпълнение на `.close()` всяко писане ще хвърли: `ValueError: I/O operation on closed file.`
