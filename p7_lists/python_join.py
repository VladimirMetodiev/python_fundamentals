# Чрез методът `.join()` мога да превърна списък с низове в един низ

# ПРИНЦИПНА СХЕМА
# separator.join(iterable)

# separator - низ, който се поставя между елементите на итерируемия обект
# iterable - списък, кортеж, или друг обект, който съдържа елементи

names = ['Vladimir', 'Metodiev']
my_name = ' '.join(names)
print(my_name)
print('-' * 50)

fruits = ['raspberry', 'plum', 'quince', 'apricot', 'apple', 'pear', 'strawberry', 'grapes']
print(', '.join(fruits))
print('-' * 50)

date = ['12', '04', '1961']
print('-'.join(date))
print('-' * 50)

# С `.join()` не мога директно да свързвам числа
hastings_date = [1066, 10, 14]
print('-'.join(map(str, hastings_date)))
print('-' * 50)

letters = ['A', 'B', 'C', 'D']
print(''.join(letters))
print('-' * 50)

text = 'XY'
print(''.join(ch * 2 for ch in text))
print('-' * 50)
