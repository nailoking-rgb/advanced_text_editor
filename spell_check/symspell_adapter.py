from PyQt6.QtCore import QObject
from symspellpy import SymSpell, Verbosity
import os
from typing import List


class SymSpellAdapter(QObject):
    """Адаптер для библиотеки SymSpell с поддержкой нескольких языков"""
    
    LANGUAGES = {
        "Русский": "ru-100k.txt",
        "English": "en-100k.txt",
    }
    
    def __init__(self):
        super().__init__()
        self.sym_spell = None
        self.enabled = True
        self.current_language = "Русский"
        self.available_languages = []
        self._init_dictionaries()
    
    def _init_dictionaries(self):
        """Проверяет доступные словари"""
        base_dir = os.path.dirname(os.path.dirname(__file__))
        dict_dir = os.path.join(base_dir, 'dict')
        
        print(f"🔍 Ищем словари в: {dict_dir}")
        self.available_languages = []
        
        if not os.path.exists(dict_dir):
            print(f"❌ Папка dict не найдена")
            self.enabled = False
            return
        
        for lang_name, filename in self.LANGUAGES.items():
            dict_path = os.path.join(dict_dir, filename)
            if os.path.exists(dict_path):
                self.available_languages.append(lang_name)
                print(f"✅ Найден словарь для {lang_name}")
        
        if not self.available_languages:
            print("❌ Не найдено ни одного словаря!")
            self.enabled = False
            return
        
        # Загружаем словарь по умолчанию
        self.set_language(self.available_languages[0])
    
    def set_language(self, language_name: str) -> bool:
        """Устанавливает язык проверки"""
        if language_name not in self.available_languages:
            return False
        
        try:
            self.sym_spell = SymSpell(max_dictionary_edit_distance=2, prefix_length=7)
            
            base_dir = os.path.dirname(os.path.dirname(__file__))
            filename = self.LANGUAGES[language_name]
            dict_path = os.path.join(base_dir, 'dict', filename)
            
            print(f"📥 Загружаем словарь {language_name}...")
            
            # Ручная загрузка словаря (обходим баг SymSpell)
            word_count = 0
            with open(dict_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    
                    parts = line.split('\t')
                    if len(parts) == 2:
                        word = parts[0].strip()
                        freq = int(parts[1].strip())
                        self.sym_spell.create_dictionary_entry(word, freq)
                        word_count += 1
            
            self.current_language = language_name
            print(f"✅ Загружено {word_count} слов для {language_name}")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка загрузки словаря: {e}")
            return False
    
    def get_available_languages(self) -> List[str]:
        return self.available_languages
    
    def get_current_language(self) -> str:
        return self.current_language
    
    def check_word(self, word: str) -> bool:
        """Проверяет отдельное слово (проверяем ВСЕ слова)"""
        if not self.enabled or not self.sym_spell:
            return True
        
        # ПРИВЕДЕНИЕ К НИЖНЕМУ РЕГИСТРУ
        word = word.lower()
        
        # Убираем пунктуацию, но длину НЕ проверяем
        word = word.strip('.,!?;:""\'()[]{}<>-—')
        if not word or word.isdigit():
            return True
        
        # Ищем точное совпадение
        suggestions = self.sym_spell.lookup(word, Verbosity.CLOSEST, max_edit_distance=0)
        return len(suggestions) > 0 and suggestions[0].term == word
    
    def suggest_words(self, word: str) -> List[str]:
        """Возвращает предложения для исправления"""
        if not self.enabled or not self.sym_spell:
            return []
        
        word = word.strip('.,!?;:""\'()[]{}<>-—')
        suggestions = self.sym_spell.lookup(word, Verbosity.CLOSEST, max_edit_distance=2)
        return [s.term for s in suggestions[:7]]