import sys

# Методът `.readline()` чете реда до натискането на Enter и запазва символа за нов ред `\n` накрая.
sys.stdout.write('Write a sentence:\n')
sentence = sys.stdin.readline()
sys.stdout.write(f'{sentence}')
