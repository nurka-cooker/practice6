from functools import reduce

numbers = [1, 2, 3, 4, 5]

# map (умножаем на 2)
mapped = list(map(lambda x: x * 2, numbers))
print("map:", mapped)

# filter (оставляем чётные)
filtered = list(filter(lambda x: x % 2 == 0, numbers))
print("filter:", filtered)

# reduce (сумма всех)
result = reduce(lambda x, y: x + y, numbers)
print("reduce:", result)