average_consumption = float(input('Enter the average fuel consumption: ')) # литра / 100 км.
distance = float(input('Enter the distance: '))

fuel_consumption = distance * (average_consumption / 100.0)
print(f'Fuel consumption: {fuel_consumption:.2f} l.')
