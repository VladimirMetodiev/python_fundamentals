import sys

invalid, two, three, four, five, six = 0, 0, 0, 0, 0, 0

try:
    students = int(input('Enter number of students: '))

    for j in range(students):
        val = int(input('Enter a student grade: '))

        if val == 2:
            two += 1
        elif val == 3:
            three += 1
        elif val == 4:
            four += 1
        elif val == 5:
            five += 1
        elif val == 6:
            six += 1
        else:
            print('Invalid grade!')
            invalid += 1

    if invalid + two + three < four + five + six:
        print('Success')
    else:
        print('Failure')
except ValueError:
    print('This is not an integer!', file=sys.stderr)
