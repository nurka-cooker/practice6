import os

# Создание папки
os.mkdir("my_folder")
print("Folder created")

# Список файлов и папок
files = os.listdir(".")
print("Files in current directory:")
print(files)