import sys

# Методът `read()` чете целият входен поток наведнъж. Четенето приключва, 
# когато получи "сигнал" за край - EOF. 

# В Linux `Ctrl+D`
# В Windows `Ctrl+Z+Enter`

sys.stdout.write('Enter some text on multiple lines and press `Ctrl+Z+Enter` to finish:\n')
input_data = sys.stdin.read()

print('=' * 50)

sys.stdout.write(f'{type(input_data)}\n')
sys.stdout.write(f'{input_data}\n')

