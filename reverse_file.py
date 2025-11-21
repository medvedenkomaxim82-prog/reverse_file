# reverse_file.py

# Читаем содержимое input.txt
with open("input.txt", "r", encoding="utf-8") as infile:
    content = infile.read()

# Переворачиваем текст по символам
reversed_content = content[::-1]

# Сохраняем в output.txt
with open("output.txt", "w", encoding="utf-8") as outfile:
    outfile.write(reversed_content)

print("Файл output.txt создан! Текст перевернут по символам.")
