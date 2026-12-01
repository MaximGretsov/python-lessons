# задача 1
x = int(input())
y = int(input())
if x >= 5 and y < 25:
    print("True")
else:
    print("False")
# Ответ на задачу: True

# задача 2
a = input()
b = input()
if a == b:
    print("True")
else:
    print("False")
# Ответ на задачу: False

# задача 3
a = int(input())
b = int(input())
c = int(input())
d = int(input())
num1_2 = 0
num3_4 = 0

if a > b:
    num1_2 = b
else:
    num1_2 = a

if c > d:
    num3_4 = d
else:
    num3_4 = c

if num1_2 > num3_4:
    print(num3_4)
else:
    print(num1_2)
# Ответ на задачу: 5

# задача 4
a = int(input())
b = int(input())
c = int(input())
d = int(input())
num1_2 = 0
num3_4 = 0

if a > b:
    num1_2 = a
else:
    num1_2 = b

if c > d:
    num3_4 = c
else:
    num3_4 = d

if num1_2 > num3_4:
    print(num1_2)
else:
    print(num3_4)
# Ответ на задачу: 30

# задача 5
a = int(input())
b = int(input())
c = int(input())
if a + b > c and a + c > b and b + c > a:
    print("True")
else:
    print("False")
# Ответ на задачу: True

# задача 6
a = int(input())
b = int(input())
c = int(input())
if a + b <= c or a + c <= b or b + c <= a:
    print("Вырожденный треугольник")
elif a == b == c:
    print("Равносторонний треугольник")
elif a != b and a != c and b != c:
    print("Разносторонний треугольник")
# Ответ на задачу: Разносторонний треугольник

# задача 7
a = int(input())
b = int(input())
c = int(input())
d = int(input())
if b < c or d < a:
    print(0)
elif a <= c and d <= b:
    print(d - c + 1)
elif c <= a and b <= d:
    print(b - a + 1)
elif a <= c:
    print(b - c + 1)
else:
    print(d - a + 1)
# Ответ на задачу: 7