def print_line():
    print('-' * 35)

a = b = 10
print(a) # 10
print(b) # 10
print_line()

list1 = list2 = [2, 4, 6, 8, 10]
print(list1)  # [2, 4, 6, 8, 10]
print(list2)  # [2, 4, 6, 8, 10]

list1[1] = 32
print(list1)  # [2, 32, 6, 8, 10]
print(list2)  # [2, 32, 6, 8, 10]
print_line()

print(list1 is list2)
print_line()

x, y, z = 0, 100, -25
print(x) # 0
print(y) # 100
print(z) # -25
print_line()

v1, v2, *v3 = 5, 20, 3, 6, 9
print(v1) # 5
print(v2) # 20
print(v3) # [3, 6, 9]
print_line()
