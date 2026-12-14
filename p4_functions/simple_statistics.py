import sys

try:
    data = [float(n) for n in input('Enter numbers separated by commas: ').split(',')]
    total = sum(data)
    count = len(data)
    average = total / count
    print(f'Average: {average:.2f}')
    highest = max(data)
    print(f'Max value: {highest}')
    lowest = min(data)
    print(f'Min value: {lowest}')
    sorted_data = sorted(data)
    # print(sorted_data)
    length = len(sorted_data)
    median_element = sorted_data[length // 2 - 1] if length % 2 == 0 else sorted_data[length // 2]
    print(f'Median element: {median_element}')
except ValueError:
    print('This is not a nuumber!', file=sys.stderr)



# Enter numbers separated by commas: 10.0,93.2,5.8,24.7,67.0,1.0,48.0,100.0,51.7,64.45
# Average: 46.59
# Max value: 100.0
# Min value: 1.0
# Median element: 48.0


# Enter numbers separated by commas: 2,4,8,16,32,64,128,256,512,1024,2048
# Average: 372.18
# Max value: 2048.0
# Min value: 2.0
# Median element: 64.0
