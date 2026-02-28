from PyQt6.QtWidgets import QWidget, QVBoxLayout
from PyQt6.QtCore import Qt

from editors.code_editor import CodeEditor
from highlighters.python_highlighter import PythonHighlighter


class EditorTab(QWidget):
    """Вкладка с редактором кода"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Создаём layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Создаём редактор
        self.editor = CodeEditor()
        self.editor.setPlaceholderText("Введите ваш Python код здесь...")
        layout.addWidget(self.editor)
        
        # Подключаем подсветку синтаксиса
        self.highlighter = PythonHighlighter(self.editor.document())
        
        # Информация о файле
        self.file_path = None
        self.is_modified = False
        
        # Подключаем сигнал изменения текста
        self.editor.textChanged.connect(self._on_text_changed)
        
    def _on_text_changed(self):
        """Вызывается при изменении текста"""
        self.is_modified = True
        
    def set_file_path(self, file_path):
        """Устанавливает путь к файлу"""
        self.file_path = file_path
        self.is_modified = False
        
    def get_file_path(self):
        """Возвращает путь к файлу"""
        return self.file_path
    
    def get_file_name(self):
        """Возвращает имя файла (без пути)"""
        if self.file_path:
            import os
            return os.path.basename(self.file_path)
        return "Новый файл"
    
    def is_modified(self):
        """Проверяет, изменён ли файл"""
        return self.is_modified
    
    def get_text(self):
        """Возвращает текст из редактора"""
        return self.editor.toPlainText()
    
    def set_text(self, text):
        """Устанавливает текст в редактор"""
        self.editor.setPlainText(text)
        self.is_modified = False
        
    def clear(self):
        """Очищает редактор"""
        self.editor.clear()
        self.file_path = None
        self.is_modified = False