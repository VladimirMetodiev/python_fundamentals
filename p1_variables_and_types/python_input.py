from datetime import datetime as dt

user_name = input('Enter your name: ')
print(f'Name (string): {user_name}')

user_age = int(input('Enter your age: '))
print(f'Age (integer): {user_age}')

user_height = float(input('Enter your height in metres: '))
print(f'Height (float): {user_height}')

list_of_integers = [int(num) for num in input('Enter a list of integers separated by commas: ').split(',')]
print(f'List of integers: {list_of_integers}')

date_input = input('Enter a date in format YYYY-MM-DD: ')
date = dt.strptime(date_input, '%Y-%m-%d')
print(f'Date: {date}')
