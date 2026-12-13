# задача 1
n = int(input())
a = [0]
for i in range(n):
    x = int(input())
    a = [i] * x
print(a)
# Ответ на задачу:  [2, 2, 2]

# задача 2
n = int(input())
a = []
for i in range(n):
    a = a + [i] * i
print(a)
# Ответ на задачу: [1, 2, 2]

# задача 3
n = int(input())
array = []
for i in range(n):
    array += [int(input())]
avg_num = sum(array) / len(array)
print(avg_num)
# Ответ на задачу: 4.2

# задача 4
n = int(input())
m = int(input())
array = []
for i in range(n):
    array += [int(input())]
for i in array:
    if i == m:
        print(array[m])
# Ответ на задачу: 32

# задача 5
n = int(input())
array = []
sum_array = 0
for i in range(n):
    array += [int(input())]
for i in range(0, len(array), 2):
    sum_array += array[i]
print(sum_array)
# Ответ на задачу: 6
