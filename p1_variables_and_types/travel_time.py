distance = float(input('Enter the distance: '))
average_speed = float(input('Enter average speed: '))

time = distance / average_speed

hours = int(time)
minutes = round((time - hours) * 60)

print(f'{hours:02d}:{minutes:02d}')
