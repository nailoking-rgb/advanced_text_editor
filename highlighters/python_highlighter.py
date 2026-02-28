from PyQt6.QtGui import QSyntaxHighlighter, QTextCharFormat, QColor, QFont
from PyQt6.QtCore import QRegularExpression


class PythonHighlighter(QSyntaxHighlighter):
    """Подсветка синтаксиса для Python"""
    
    def __init__(self, parent=None):
        super().__init__(parent)

        self.highlighting_rules = []

        # ----- НАСТРОЙКА ФОРМАТОВ -----

        # Ключевые слова
        keyword_format = QTextCharFormat()
        keyword_format.setForeground(QColor(86, 156, 214))
        keyword_format.setFontWeight(QFont.Weight.Bold)

        keywords = [
            'and', 'assert', 'break', 'class', 'continue', 'def',
            'del', 'elif', 'else', 'except', 'exec', 'finally',
            'for', 'from', 'global', 'if', 'import', 'in',
            'is', 'lambda', 'not', 'or', 'pass', 'print',
            'raise', 'return', 'try', 'while', 'with', 'yield',
            'None', 'True', 'False', 'as'
        ]

        for word in keywords:
            pattern = QRegularExpression(r'\b' + word + r'\b')
            self.highlighting_rules.append((pattern, keyword_format))

        # Строки в двойных кавычках
        string_format = QTextCharFormat()
        string_format.setForeground(QColor(206, 145, 120))

        self.highlighting_rules.append((
            QRegularExpression(r'"[^"\\]*(\\.[^"\\]*)*"'),
            string_format
        ))

        # Строки в одинарных кавычках
        self.highlighting_rules.append((
            QRegularExpression(r"'[^'\\]*(\\.[^'\\]*)*'"),
            string_format
        ))

        # Комментарии
        comment_format = QTextCharFormat()
        comment_format.setForeground(QColor(87, 166, 74))
        comment_format.setFontItalic(True)

        self.highlighting_rules.append((
            QRegularExpression(r'#[^\n]*'),
            comment_format
        ))

        # Числа (целые)
        number_format = QTextCharFormat()
        number_format.setForeground(QColor(181, 206, 168))

        self.highlighting_rules.append((
            QRegularExpression(r'\b[0-9]+\b'),
            number_format
        ))

        # Числа с плавающей точкой
        self.highlighting_rules.append((
            QRegularExpression(r'\b[0-9]+\.[0-9]+\b'),
            number_format
        ))

        # Функции (после def)
        function_format = QTextCharFormat()
        function_format.setForeground(QColor(220, 220, 170))

        self.highlighting_rules.append((
            QRegularExpression(r'\bdef\s+([a-zA-Z_][a-zA-Z0-9_]*)\b'),
            function_format
        ))

        # Классы (после class)
        class_format = QTextCharFormat()
        class_format.setForeground(QColor(78, 201, 176))
        class_format.setFontWeight(QFont.Weight.Bold)

        self.highlighting_rules.append((
            QRegularExpression(r'\bclass\s+([a-zA-Z_][a-zA-Z0-9_]*)\b'),
            class_format
        ))

    def highlightBlock(self, text):
        for pattern, format in self.highlighting_rules:
            match_iterator = pattern.globalMatch(text)
            while match_iterator.hasNext():
                match = match_iterator.next()
                self.setFormat(match.capturedStart(), match.capturedLength(), format)