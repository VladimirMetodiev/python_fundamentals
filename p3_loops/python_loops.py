def print_line():
    print('-' * 10)

for i in range(5):
    print(i)
print_line()

for i in range(1, 5):
    print(i)
print_line()

for i in range(0, 7, 2):
    print(i)
print_line()

for i in range(5, 0, -1):
    print(i)
print_line()

data = 'Java'

for j in data:
    print(j)
print_line()

data_list = ['K', 'o', 't', 'l', 'i', 'n']

for k in data_list:
    print(k)
print_line()

for j in range(1, 5):
    for k in range(j):
        print(k, end=' ')
    print()
print_line()

counter = 1

while counter < 4:
    print(counter)
    counter += 1
print_line()

countdown = 3

while countdown > 0:
    print(countdown)
    countdown -= 1
print_line()

# Когато в условието на while-цикъл бъде поставено `True`, 
# той се превръща в безкраен цикъл.
# Понякога се налага цикълът да бъде прекъснат. Тогава се 
# използва командата `break`. Тя прекъсва изпълнението на цикъла.

names = ['Anastasia', 'Anna', 'Boriana', 'Gergana', 'Liliana', 'Svetoslava']
index = 0

while True:
    current_name = names[index]
    if current_name == 'Boriana' or index == len(names):
        break
    print(current_name)
    index += 1
print_line()

# Понякога се налага да бъде изпусната една или повече итерации на цикъла. 
# Тогава се използва командата `continue`. Тя пропуска текущата итерация и 
# преминава към следващата.

numbres = [125, -1, 37 -1, 64, 73, 5, -1, 49, -1, 221, 56]

for j in numbres:
    if j == -1:
        continue
    print(j)
print_line()

# В Python циклите могат да завършват с `else` клауза.

nums = [2, 4, 8, 16, 32, 64]

for n in nums:
    if n % 3 == 0 or n % 7 == 0:
        break
    print(n)
else:
    print('The loop finished without a break')
print_line()
