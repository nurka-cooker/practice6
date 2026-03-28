# Чтение всего файла
with open("example.txt", "r") as f:
    content = f.read()
    print("Full text:")
    print(content)

# Чтение построчно
with open("example.txt", "r") as f:
    print("\nLine by line:")
    for line in f:
        print(line.strip())

# Чтение как список
with open("example.txt", "r") as f:
    lines = f.readlines()
    print("\nAs list:")
    print(lines)