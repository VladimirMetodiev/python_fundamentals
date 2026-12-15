import math

def print_line():
    print('-' * 28)

# Константи
print(math.pi)
print(math.e)
print_line()

# Закръгляне
number = 5.8
print(math.ceil(number))  # нагоре
print(math.floor(number)) # надолу
print_line()

# Абсолютна стойност
print(math.fabs(-101))
print_line()

# Остатък от деление
print(math.fmod(11, 8))
print_line()

# Корен квадратен
print(math.sqrt(625))
print_line()

# sin, cos, tan - като аргумент приемат стойност в радиани
angle_radians = math.radians(30)
print(math.sin(angle_radians))
print(math.cos(angle_radians))
print(math.tan(angle_radians))
print_line()

angle_radians = math.radians(45)
print(math.sin(angle_radians))
print(math.cos(angle_radians))
print(math.tan(angle_radians))
print_line()

angle_radians = math.radians(60)
print(math.sin(angle_radians))
print(math.cos(angle_radians))
print(math.tan(angle_radians))
print_line()

# `math.log(x, base)`
# Когато е подаден 1 аргумент изчислява натурален логаритъм (с основа Неперовото число)
# Когато са подадени два аргумента изчислява логаритъм при произволна основа

print(math.log(math.e)) # 1.0
print(math.log(10))     # 2.302585092994046
print(math.log(8, 2))   # 3.0 (2^3 == 8)
print(math.log(81, 3))  # 4.0 (3^4 == 81)
print_line()

# `math.log10(x)` - Изчислява логаритъм при основа 10
print(math.log10(100))
print(math.log10(1000000))
print_line()

# `math.log2(x)` - Изчислява логаритъм при основа 2
print(math.log2(1024))
print(math.log2(1048576))
print_line()
