# задача 1
array = []
n = int(input())
array.append(n)
m = int(input())
array.append(m)
print(array, end = " ")
print(array[0] + array[1])
# Ответ на задачу: [12, 34] 46

# задача 2
string = input()
words = []
for word in string.split():
    words.append(word)
print(words[0] + " " + words[-1])
# Ответ на задачу: Программирование школы

# задача 3
string = input()
words = []
for word in string.split():
    words.append(word)
longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word
print(longest)
# Ответ на задачу: нетипичный

# задача 4
n = int(input())
array = []
sum_array = 0
for i in range(1, n + 1):
    if i % 3 == 0 or i % 5 == 0:
        array.append(i)
for i in array:
    sum_array += i
print(sum_array)
# Ответ на задачу: 234168

# задача 5
string = input()
words = []
for word in string.split():
    words.append(word)
most_frequent = ""
max_count = 0
for word in words:
    count = words.count(word)
    if count > max_count:
        max_count = count
        most_frequent = word
print(most_frequent)
# Ответ на задачу: cat