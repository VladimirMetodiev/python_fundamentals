MAX_ATTEMPTS = 3
attempts = 0
level = -1
users = {'Admin': '_TN*5734jN5k', \
         'Guest': '', \
         'Andrew': 'throw tomatoes', \
         'Lora': 'I just want a man', \
         'Vladimir': 'At5InTheMorningIThinkInJava!'}

while (login := input('Login: ')) not in users:
    print('There is not such user.')
    attempts += 1
    if attempts == MAX_ATTEMPTS:
        login = 'Guest'
        break

attempts = 0

while (password := input('Password: ')) != users[login]:
    print('Wrong password.')
    attempts += 1
    if login == 'Guest' or attempts == MAX_ATTEMPTS:
        password = ''
        break

if login == 'Admin' and password == users[login]:
    level = 10
elif login == 'Guest' or password == '':
    level = 0
elif login in users and password == users[login]:
    level = 5

print(f'{login} your access level is {level}.')

if level:
    print('Welcome!')
else:
    print('Access denied.')
