D = [2, 4, 6, 8, 0, 3, 4, 2, 3, 5, 1, 2]
f = max(filter(lambda x : x ** 2 % 9 == 0, D))
print(f)