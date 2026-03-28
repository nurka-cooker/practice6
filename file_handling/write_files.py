# Запись (перезапись файла)
with open("example.txt", "w") as f:
    f.write("Hello\n")
    f.write("World\n")

print("File written with 'w'")

# Добавление (append)
with open("example.txt", "a") as f:
    f.write("New line added\n")

print("Text appended")

# Читаем, чтобы проверить
with open("example.txt", "r") as f:
    print("\nFinal content:")
    print(f.read())