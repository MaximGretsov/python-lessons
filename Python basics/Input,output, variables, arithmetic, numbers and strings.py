from cmath import sqrt

# задача 1
str1 = input()
str2 = input()
str3 = input()
print(str1 + str2 + str3)
# Ответ на задачу: Программирование после школы!

# задача 2
a = int(input())
b = int(input())
result = (
    2**8 * a**8
    - 2**4 * a**4
    + 2**2 * a**2
    - 2 * b
    + 1 / 2 * sqrt(b)
    + (a * b) ** (a + b) / 2
)
print(result)
# Ответ на задачу: 32134205104895.5

# задача 3
a = input()
b = input()
print(a + b, end="!")
# Ответ на задачу: 23!

# задача 4
a = int(input())
b = int(input())
c = int(input())
print("(", end="")
print(a, b, sep=" + ", end=" - ")
print(c, ") % 10", sep="", end=" = ")
print((a + b - c) % 10)
# Ответ на задачу: (123 + 456 - 789) % 10 = 0

# задача 5
x = int(input())
print(x + 1, x - 1, sep="")
# Ответ на задачу: 2523

# задача 6
sm = int(input())
print(sm // 100000)
# Ответ на задачу: 1234
