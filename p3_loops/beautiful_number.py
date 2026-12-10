result = []

for n in range(100, 1000):
    first = n // 100
    middle = (n // 10) % 10
    last = n % 10

    if pow(first, 2) + pow(last, 2) == pow(middle, 2):
        result.append(n)

print(result)
