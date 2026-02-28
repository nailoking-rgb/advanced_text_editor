from PyQt6.QtCore import QObject
from typing import List

from .symspell_adapter import SymSpellAdapter as SpellCheckerImpl


class SpellChecker(QObject):
    """Фасад для проверки орфографии"""
    
    def __init__(self):
        super().__init__()
        self.impl = SpellCheckerImpl()
        self.enabled = True
    
    @property
    def enabled(self):
        return self.impl.enabled
    
    @enabled.setter
    def enabled(self, value):
        self.impl.enabled = value
    
    @property
    def hs(self):
        return self.impl
    
    def check_word(self, word: str) -> bool:
        return self.impl.check_word(word)
    
    def suggest_words(self, word: str) -> List[str]:
        return self.impl.suggest_words(word)
    
    # 👇 ДОБАВЛЯЕМ НЕДОСТАЮЩИЕ МЕТОДЫ
    def get_available_languages(self) -> List[str]:
        """Возвращает список доступных языков"""
        return self.impl.get_available_languages()
    
    def get_current_language(self) -> str:
        """Возвращает текущий язык"""
        return self.impl.get_current_language()
    
    def set_language(self, language: str) -> bool:
        """Устанавливает язык проверки"""
        return self.impl.set_language(language)