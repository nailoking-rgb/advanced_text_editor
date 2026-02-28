from PyQt6.QtGui import QSyntaxHighlighter, QTextCharFormat, QColor
from PyQt6.QtCore import QTimer, QRect
import re


class SpellHighlighter(QSyntaxHighlighter):
    """Подсвечивает орфографические ошибки (с ручным управлением)"""

    def __init__(self, parent, spell_checker):
        super().__init__(parent)
        self.spell_checker = spell_checker
        self.error_format = QTextCharFormat()
        self.error_format.setUnderlineColor(QColor(255, 0, 0))
        self.error_format.setUnderlineStyle(QTextCharFormat.UnderlineStyle.SpellCheckUnderline)

        # Регулярка для слов (минимум 3 буквы)
        self.word_regex = re.compile(r'\b[а-яА-Яa-zA-ZёЁ]{3,}\b')

        # Кэш проверенных слов
        self.cache = {}
        self.cache_size = 2000

        # ВАЖНО: Флаг для полного отключения автоматической проверки
        self.block_highlighting = False

    def highlightBlock(self, text):
        """Вызывается для каждого блока текста"""
        # ПОЛНОСТЬЮ ПРОПУСКАЕМ, если блокировка включена
        if self.block_highlighting:
            return

        if not self.spell_checker.enabled or not self.spell_checker.hs:
            return

        # Проверяем слова
        for match in self.word_regex.finditer(text):
            word = match.group()
            start = match.start()

            if not self._check_word_cached(word):
                self.setFormat(start, len(word), self.error_format)

    def _check_word_cached(self, word):
        """Проверка слова с кэшированием"""
        if word in self.cache:
            return self.cache[word]

        result = self.spell_checker.check_word(word)
        self.cache[word] = result

        if len(self.cache) > self.cache_size:
            self.cache = dict(list(self.cache.items())[-500:])

        return result

    def pause_highlighting(self):
        """Полностью отключает автоматическую проверку"""
        self.block_highlighting = True

    def resume_highlighting(self):
        """Включает проверку обратно"""
        self.block_highlighting = False

    def force_rehighlight(self):
        """Принудительная проверка всего документа"""
        self.block_highlighting = False
        self.rehighlight()