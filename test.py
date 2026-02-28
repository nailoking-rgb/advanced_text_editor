# 📄 test_symspell_deep.py
import os
from symspellpy import SymSpell, Verbosity

print("🧪 ГЛУБОКИЙ тест SymSpell")
print("=" * 60)

dict_path = os.path.join('dict', 'ru-100k.txt')
print(f"📖 Словарь: {dict_path}")

if not os.path.exists(dict_path):
    print("❌ Файл словаря не найден!")
    exit(1)

# Покажем содержимое словаря (первые 20 строк)
print("\n📋 Первые 20 строк словаря:")
with open(dict_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for i, line in enumerate(lines[:20]):
        print(f"   {i+1:2d}: {line.strip()}")

print(f"\n📊 Всего строк в словаре: {len(lines)}")

# Создаём SymSpell с подробными настройками
print("\n🔧 Создаём SymSpell...")
sym_spell = SymSpell(
    max_dictionary_edit_distance=2,
    prefix_length=7,
    count_threshold=1  # Минимальная частота для включения в словарь
)

# Загружаем словарь
print("📥 Загружаем словарь...")
try:
    load_count = sym_spell.load_dictionary(dict_path, term_index=0, count_index=1)
    print(f"✅ Загружено {load_count} слов (по данным SymSpell)")
except Exception as e:
    print(f"❌ Ошибка загрузки: {e}")
    exit(1)

# Проверяем размер словаря через внутренние методы
print(f"\n📊 Статистика SymSpell:")
print(f"   - Всего слов в словаре: {sym_spell.word_count}")
print(f"   - Макс. дистанция: {sym_spell.max_dictionary_edit_distance}")
print(f"   - Длина префикса: {sym_spell.prefix_length}")

# Создаём небольшой тестовый словарь прямо в коде
print("\n🔧 Создаём временный тестовый словарь...")
temp_sym_spell = SymSpell(max_dictionary_edit_distance=2, prefix_length=7)
temp_words = [
    ("и", 1),
    ("в", 2),
    ("на", 3),
    ("привет", 100),
    ("hello", 50)
]

for word, freq in temp_words:
    temp_sym_spell.create_dictionary_entry(word, freq)
print(f"✅ Создано {len(temp_words)} тестовых записей")

# Проверяем тестовый словарь
print("\n🔍 Поиск в ТЕСТОВОМ словаре:")
for word, _ in temp_words:
    suggestions = temp_sym_spell.lookup(word, Verbosity.CLOSEST, max_edit_distance=0)
    print(f"   '{word}': {'НАЙДЕНО' if suggestions else 'НЕ НАЙДЕНО'}")

# Возвращаемся к основному словарю
print("\n" + "=" * 60)
print("🔍 ПОИСК В ОСНОВНОМ СЛОВАРЕ")
print("=" * 60)

test_words = ["и", "в", "на", "привет", "только"]

for word in test_words:
    print(f"\n--- Ищем: '{word}' ---")
    
    # Прямой поиск
    suggestions = sym_spell.lookup(word, Verbosity.CLOSEST, max_edit_distance=0)
    if suggestions:
        print(f"✅ НАЙДЕНО: {suggestions[0].term} (частота: {suggestions[0].count})")
    else:
        print("❌ Не найдено")
        
        # Попробуем разные варианты регистра
        print(f"   Пробуем с заглавной: '{word.capitalize()}'")
        suggestions = sym_spell.lookup(word.capitalize(), Verbosity.CLOSEST, max_edit_distance=0)
        if suggestions:
            print(f"      ✅ НАЙДЕНО: {suggestions[0].term}")
        
        # Попробуем искать с расстоянием
        suggestions = sym_spell.lookup(word, Verbosity.CLOSEST, max_edit_distance=2)
        if suggestions:
            print(f"   Ближайшие совпадения:")
            for s in suggestions[:3]:
                print(f"      → '{s.term}' (расстояние: {s.distance})")

print("\n✅ Тест завершён")