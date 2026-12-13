# задача 1
def sum_array(array):
    return sum(array)


print(sum_array([1, 7, 42, 12, 10, 1, 4, 0]))
# Ответ на задачу: 77


# задача 2
def check_diaposon(num, l, r):
    return l <= num <= r


print(check_diaposon(7, 1, 9))
# Ответ на задачу: True


# задача 3
def check_is_perfect(num):
    return sum([i for i in range(1, num) if num % i == 0]) == num and num > 0


print(check_is_perfect(8128))
# Ответ на задачу: True


# задача 4
def chec_is_palindrome(num):
    return str(num) == str(num)[::-1]


print(chec_is_palindrome(1234567899876554321))
# Ответ на задачу: False


# задача 5
def check_is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


print(check_is_prime(123321))
# Ответ на задачу: False

# задача 6
n = int(input())


def find_fibonacci(n):
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_fib = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_fib)
    return fib_sequence[n - 1]


print(find_fibonacci(n))
# Ответ на задачу: 34
