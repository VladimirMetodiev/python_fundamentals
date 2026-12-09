import sys

user_score = -1
grade = ''

while True:
    try:
        print('Enter a user score:')
        user_score = int(input())
        if 0 <= user_score <= 100:
            break
        else:
            print('Wrong value. Please, enter a value between 0 and 100.')
    except ValueError:
        print('This is not an integer.', file=sys.stderr)
        # sys.exit(1)

if user_score >= 90:
    grade = 'Excellent'
elif user_score >= 75:
    grade = 'Very good'
elif user_score >= 50:
    grade = 'Good'
else:
    grade = 'Low'

print(grade)
