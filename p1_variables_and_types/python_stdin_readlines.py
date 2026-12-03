import sys

# Методът `.readlines()` чете всички редове и ги връща като списък.
# Четенето завършва когато получи "сигнал" за край - EOF. 

lines = sys.stdin.readlines()

for line in lines:
    sys.stdout.write(f'{line.strip()}\n')

# Методът `.close()` затваря потока. След изпълнението на `.close()` всеки опит за четене ще хвърли ValueError.
sys.stdin.close()
