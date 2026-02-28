# 📄 fix_dict_once_and_for_all.py
import os

input_path = 'dict/ru-100k.txt'
# ВРЕМЕННО сохраняем в новый файл, чтобы не потерять исходный
temp_path = 'dict/ru-100k_temp.txt'

print(f"📖 Читаем исходный словарь: {input_path}")

with open(input_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"📊 Всего строк: {len(lines)}")

# Сначала пишем во временный файл
with open(temp_path, 'w', encoding='utf-8') as f:
    for i, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        
        # Берём только первое слово
        word = line.split()[0]
        frequency = i + 1
        f.write(f"{word}\t{frequency}\n")
        
        if i < 10:
            print(f"  {word}\t{frequency}")

print(f"\n✅ Временный словарь создан: {temp_path}")
print(f"📦 Размер: {os.path.getsize(temp_path)} байт")

# Заменяем оригинальный файл
os.replace(temp_path, input_path)
print(f"✅ Оригинальный словарь {input_path} заменён на исправленную версию")