# задача 1
n = int(input())
array = []
for i in range(n + 1):
    if i % 3 == 0 and i % 6 != 0:
        array.append(i)
print(*array)
# Ответ на задачу: 3 9 15

# задача 2
n = int(input())
array = []
for i in range(10, n + 1):
    if i % 2 == 0:
        array.append(i)
print(*array)
# Ответ на задачу: 10 12 14 16

# задача 3
n = int(input())
array = []
sum_odd = 0
if n % 2 == 0:
    for i in range(1, n + 1):
        if i % 2 == 0:
            array.append(i)
    print(len(array))
else:
    for i in range(1, n + 1):
        if i % 2 != 0:
            sum_odd += i
    print(sum_odd)
# Ответ на задачу: 50 2500

# задача 4
n = int(input())
array = []
if n % 3 == 0:
    m = int(input())
    for i in range(1, n + 1):
        if i % m == 0:
            array.append(i)
    print(len(array))
else:
    for i in range(1, n + 1):
        array.append(n ** i)
    print(*array)
# Ответ на задачу: 8 64 512 4096 32768 262144 2097152 16777216 14

# задача 5
a = int(input())
b = int(input())
n = int(input())
array = []
for i in range(1, n + 1):
    x  = int(input())
    if x ** 2 == (a ** 2 + b ** 2) and x > 10 and (x % 3 == 0 or x % 4 == 0):
        array.append(x)
print(len(array))
# Ответ на задачу: 1