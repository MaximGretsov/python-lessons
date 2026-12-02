# задача 1
x = int(input())
while (x % 2 != 0 and x % 5 != 0):
    x = int(input())

# задача 2
for i in range(10):
    print(i)

# задача 3
k = int(input())
n = int(input())
total = 0
while (k <= n):
    if (k % 2 == 1):
        total += k
    k += 1
print(total)
# Ответ на задачу: 768182441

# задача 4
n = int(input())
res = 1
for i in range(1, n + 1):
    res *= i
print(res)
# Ответ на задачу: 3628800