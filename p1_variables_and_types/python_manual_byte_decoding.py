import sys

# Кодировка
print(sys.stdin.encoding)  # utf-8
print(sys.stdout.encoding) # utf-8
print(sys.stderr.encoding) # utf-8

# `sys.stdin.buffer` представлява бинарен поток, а `.readline()` връща bytes;
data = sys.stdin.buffer.readline()     # Anna
print(type(data))                      # <class 'bytes'>
print(data)                            # b'Anna\r\n'

# "Ръчно" декодиране на байтовете при вход
line = sys.stdin.buffer.readline().decode('utf-8')   # Vladimir
print(type(line))                                    # <class 'str'>
print(line)                                          # Vladimir
