# задача 1
for i in range(1, 11):
    for j in range(1, 11):
        print(i * j, end=" ")
    print()
# Ответ на задачу: 1 2 3 4 5 6 7 8 9 10
# 2 4 6 8 10 12 14 16 18 20
# 3 6 9 12 15 18 21 24 27 30
# 4 8 12 16 20 24 28 32 36 40
# 5 10 15 20 25 30 35 40 45 50
# 6 12 18 24 30 36 42 48 54 60
# 7 14 21 28 35 42 49 56 63 70
# 8 16 24 32 40 48 56 64 72 80
# 9 18 27 36 45 54 63 72 81 90
# 10 20 30 40 50 60 70 80 90 100

# задача 2
l = int(input())
r = int(input())
counter = 0
for i in range(l, r + 1):
    for j in range(l, r + 1):
        for k in range(l, r + 1):
            if i**2 + j**2 == k**2:
                counter += 1
print(counter)
# Ответ на задачу: 26

# задача 3
n = int(input())
for i in range(n):
    for j in range(i + 1, n):
        sum_i = 0
        sum_j = 0
        for a in range(1, i):
            if i % a == 0:
                sum_i += a
        for b in range(1, j):
            if j % b == 0:
                sum_j += b
        if i == sum_j and j == sum_i:
            print(i, j)
# Ответ на задачу: 220 284

# задача 4
for number in range(1000, 10000):
    if (
        number
        == (number // 1000) ** 4
        + ((number // 100) % 10) ** 4
        + ((number // 10) % 10) ** 4
        + (number % 10) ** 4
    ):
        print(number)
# Ответ на задачу: 1634 8208 9474
