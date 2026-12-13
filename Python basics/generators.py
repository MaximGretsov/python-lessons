# задача 1
print(sum([i**2 for i in range(1, 101)]))
# Ответ на задачу: 338350

# задача 2
a = [i for i in range(0, 20, 2)]
b = [x * 2 for x in a]
c = b[::2]
print(c)
# Ответ на задачу: [0, 8, 16, 24, 32]

# задача 3
print(len([i for i in range(1, 21) if i % 2 == 0]))
# Ответ на задачу: 10

# задача 4
array = [64, 8, 72, 1, 56, 78, 7, 59, 9, 80]
print(len([i for i in array[::2] if i % 2 == 0]))
# Ответ на задачу: 3

# задача 5
print(len([i for i in range(1, 1001) if i % 7 == 0 or i % 11 == 0]))
# Ответ на задачу: 220
