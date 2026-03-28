import shutil
import os

# Копирование файла
shutil.copy("demofile.txt", "copy.txt")
print("File copied")

# Удаление файла
if os.path.exists("copy.txt"):
    os.remove("copy.txt")
    print("File deleted")
else:
    print("File does not exist")