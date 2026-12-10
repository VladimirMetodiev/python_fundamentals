result = []

for n in range(10, 100):
    first = n // 10
    second = n % 10

    diff = abs(first - second)

    if diff <= 3:
        result.append(n)

print(result)
