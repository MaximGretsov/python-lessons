# Задача 1
def f(a,b):
    return 18 * a * b
print(f(1,2))
# Ответ на задачу: 2. NameError: name ’b’ is not defined


# Задача 2
summa = 0
for i in range(1, 11):
    summa += i
print("The sum is: ", summa)
# Ответ на задачу: 3. NameError: name ‘summa‘ is not defined


# Задача 3
def is_even(n):
    if n % 2 == 0:
        print(n, "is even")
    else:
        print(n, "is odd")
is_even(4)
# Ответ на задачу: 3. TypeError: not all arguments converted during string formatting


# Задача 4
def factorial(n):
    if n < 0:
        return None
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)
# Ответ на задачу: Нужно было поменять знак в последнем return 


# Задача 5
def is_palindrome(s):
    s = s.lower()
    for i in range(len(s)):
        if s[i] != s[len(s) - 1 - i]:
            return False
    return True
# Ответ на задачу: IndexError при i = 0. Исправление: s[len(s) - 1 - i].


# Задача 6
def multiplylist(lst):
    if len(lst) == 0:
        return None
    else:
        result = 1
        for i in lst:
            result = result * i
        return result
# Ответ на задачу: Код умножает result на индексы. Нужно перебирать элементы напрямую или умножать на lst[i].