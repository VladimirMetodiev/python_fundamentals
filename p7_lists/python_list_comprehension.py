# List Comprehension: Създаването на списък чрез израз предлага по-кратка 
# и по-ефективна синтактична конструкция, за създаването на нов списък, 
# въз основа на елементите на итерируем обект.

# ПРИНЦИПНА СХЕМА: 
# new_list = [expression for item in iterable if condition == True]

# `expression` - израз, в който може да се променя елемента;
# `for item in iterable` - конструкция итерираща елементите;
# `if condition` - условие при изпълнението на което се взима елемента;

data = '1,2,3,4,5,6,7,8,9,10'.split(',')

new_list_1 = [int(n) for n in data]
print(new_list_1)

new_list_2 = [n for n in new_list_1 if n % 2 != 0]
print(new_list_2)

new_list_3 = [n ** 2 for n in new_list_2]
print(new_list_3)

new_list_4 = [n for n in range(10, 101, 10)]
print(new_list_4)

vegetables = ['onion', 'cucumber', 'carrot', 'parsley', 'tomato']
letters = [v[0] for v in vegetables if v != 'carrot']
print(letters)

upper_letter = [lt.upper() for lt in letters]
print(upper_letter)

money = ['lev', 'yuan', 'dollar', 'euro', 'thaler', 'yuan', 'rupee', 'lev', 'dollar', 'ruble']
new_money = [m if m != 'lev' else 'euro' for m in money]
print(new_money)

matrix = [[k * j for j in range(1, 4)] for k in range(1, 4)]
print(matrix)
