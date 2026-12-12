# ПРИНЦИПНА СХЕМА:
# new_dictionary = {key: value for (key, value) in iterable if condition}

# key: елементът, който се използва като ключ в речника;
# value: елементът, който се използва като стойност в речника;
# iterable: всяка последователност или колекция, през която може да се итерира;
# condition: условие, при което се включат само определени елементи;

num_sequence = {x: x ** 2 for x in range(1, 5)}
print(num_sequence)

names = ['Anna', 'Ema', 'Bojana', 'Gergana', 'Sofia', 'Victoria']
name_lengths = {name: len(name) for name in names}
print(name_lengths)

metals = {m.upper(): len(m) for m in ['molybdenum', 'aluminum', 'iron', 'ruthenium', 'copper', 'magnesium']}
print(metals)

keys = [1, 2, 3, 4, 5]
values = ['Alexander', 'Boris', 'Zlatan', 'Ivan', 'Svetoslav']
name_dictionary = {k: v for (k , v) in zip(keys, values)}
print(name_dictionary)

# Методът fromkeys() създава речник, като приема група ключове и 
# присвоява една и съща стойност на всичките.

bool_dictionary = dict.fromkeys(range(1, 6), True)
print(bool_dictionary)

letters = {lt: ord(lt) for lt in 'galaxy'}
print(letters)

cube_dictionary = {j: j ** 3 for j in range(11) if j ** 3 % 4 == 0}
print(cube_dictionary)
