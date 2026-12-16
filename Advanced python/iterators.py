ranks = ["6", "7", "8", "9", "10", "Валет", "Дама", "Король", "Туз"]
suits = ["Крести", "Пики", "Черви", "Бубны"]
deck: list[str] = []

"""Выдаёт 36 карт по одной в формате «6 Крести»."""
for suit in suits:
    for rank in ranks:
        deck.append(f"{rank} {suit}")

deck_iter = iter(deck)
"""Печатает карты и сообщение о завершении перебора."""
for i in range(36):
    print(next(deck_iter))
try:
    next(deck_iter)
except StopIteration:
    print("Stop iteration")