names = ["Alice", "Bob", "Charlie"]

# enumerate
for i, name in enumerate(names):
    print(i, name)

# zip
ages = [20, 25, 30]

for name, age in zip(names, ages):
    print(name, age)