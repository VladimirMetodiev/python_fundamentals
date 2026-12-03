import sys

# Кодировка
print(sys.stdout.encoding) # utf-8

# `sys.stdout.buffer` представлява бинарен поток
sys.stdout.buffer.write(b'Bytes without decoding\n')

# Ръчно кодиране при изход
sys.stdout.buffer.write('Singapore\n'.encode('utf-8'))
