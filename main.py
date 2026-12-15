import io
import sys

print('EXPERIMENTS:')

# За да симулирам потребителски вход чрез подготвен от мен низ, 
# е нужно да пренасоча стандартния вход `sys.stdin` с помощта на 
# вградения модул `io.StringIO`.

# `io.StringIO()` превръща обикновения низ в обект, който се държи 
# като поток от данни.

# `sys.stdin` е стандартния вход от който се чете. След като го презапиша, 
# `input()` ще чете данните от низа.

# Ако искам да използвам оригиналния вход от клавиатурата, мога да го 
# запиша и когато ми е нужно да го възстановя.

# Записвам оригиналният вход от клавиатурата
original_stdin = sys.stdin

source_1 = 'This is a demonstration of changing the user input.'
sys.stdin = io.StringIO(source_1)

data = input()
print(data)

source_2 = '2,4,8,16\n3,9,27,81'
sys.stdin = io.StringIO(source_2)

int_list = [int(n) for n in input().split(',')]
print(int_list) # [2, 4, 8, 16]

int_list = [int(n) for n in input().split(',')]
print(int_list) # [3, 9, 27, 81]

# Възстановявам оригиналният вход от клавиатурата
sys.stdin = original_stdin

data = input('Please enter some text: ')
print(data)
