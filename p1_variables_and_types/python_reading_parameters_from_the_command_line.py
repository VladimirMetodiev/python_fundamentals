import sys

# python python_reading_parameters_from_the_command_line.py Boris Stoian Plamen Vladimir
# args = sys.argv # Получавам достъп до елементите на списъка `argv`
# args = sys.argv[1:] # Получавам копия на всички елементи от списъка `argv`, без `sys.argv[0]` - името на скрипта
args = sys.argv[:] # Получавам копия на всичките елементи от списъка `argv`

print(f'Script name: {sys.argv[0]}')
print('=' * 30)

for element in args:
    print(element)
