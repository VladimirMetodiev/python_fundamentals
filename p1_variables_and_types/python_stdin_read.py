import sys

# Методът `read()` чете целият входен поток наведнъж. Четенето приключва, 
# когато получи "сигнал" за край - EOF. 

# В Linux `Ctrl+D`
# В Windows `Ctrl+Z+Enter`

sys.stdout.write('Enter some text on multiple lines and press `Ctrl+Z+Enter` to finish:\n')
text = sys.stdin.read()
sys.stdout.write(f'{'=' * 50}\n')
sys.stdout.write(f'{text}\n')
