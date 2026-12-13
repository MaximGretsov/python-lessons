# задача 1
def array_to_dict(array):
    return {number: number for number in array}


print(array_to_dict([1, 2, 3, 4, 5]))
# Ответ на задачу: {1: 1, 2: 2, 3: 3, 4: 4, 5: 5}


# задача 2
def print_dict(n):
    print({i: i**2 for i in range(1, n + 1)})


print_dict(5)
# Ответ на задачу: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}


# задача 3
data = {"data1": 375, "data2": 567, "data3": -37, "data4": 21}


def multiply_dict_values(data):
    result = 1
    for value in data.values():
        result *= value
    return result


print(multiply_dict_values(data))
# Ответ на задачу:-165209625


# задача 4
text = input()
punctuation = set(".,:;!?")
count = 0

for char in text:
    if char in punctuation:
        count += 1
print(count)
# Ответ на задачу: 12


# задача 5
text = input()
digits = set()

for char in text:
    if char in "0123456789":
        digits.add(char)

if digits:
    print("".join(sorted(digits)))
else:
    print("NO")
# Ответ на задачу: 12456789
