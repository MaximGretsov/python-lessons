recursive_caesar_salad = ["lettuce", "chicken", "cheese", "sauce", "tomatoes", "croutons"]
recursive_caesar_salad.append(recursive_caesar_salad)

"""# Добавляем соль и перец при втором обращении к списку."""
recursive_caesar_salad[6].append("salt")
recursive_caesar_salad[6].append("pepper")

print(recursive_caesar_salad[4], recursive_caesar_salad[-1])