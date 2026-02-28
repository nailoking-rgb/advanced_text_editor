from PyQt6.QtWidgets import QStatusBar, QLabel
from PyQt6.QtCore import QTimer


class StatusBarManager:
    """Класс для управления строкой состояния"""
    
    def __init__(self, main_window, tab_widget):
        self.main_window = main_window
        self.tab_widget = tab_widget
        
        # Создаём метки
        self.cursor_label = QLabel("Стр: 1, Кол: 1")
        self.char_count_label = QLabel("Символов: 0")
        self.line_count_label = QLabel("Строк: 1")
        self.tab_info_label = QLabel("Вкладка: 1/1")
        self.lang_label = QLabel("Python")
        
        # Таймер для отложенного обновления
        self.update_timer = QTimer()
        self.update_timer.setSingleShot(True)
        self.update_timer.timeout.connect(self._do_update)
        
    def create_status_bar(self):
        """Создаёт и настраивает строку состояния"""
        status_bar = QStatusBar()
        self.main_window.setStatusBar(status_bar)
        
        # Добавляем виджеты
        status_bar.addWidget(self.cursor_label)
        status_bar.addWidget(self.char_count_label)
        status_bar.addWidget(self.line_count_label)
        status_bar.addWidget(self.tab_info_label)
        status_bar.addPermanentWidget(self.lang_label)
        
        # Первоначальное обновление
        self.update()
        
    def get_current_editor(self):
        """Возвращает редактор текущей вкладки"""
        current_tab = self.tab_widget.currentWidget()
        if current_tab and hasattr(current_tab, 'editor'):
            return current_tab.editor
        return None
        
    def update(self):
        """Планирует обновление с задержкой"""
        self.update_timer.start(100)  # 100 мс задержка
        
    def _do_update(self):
        """Реальное обновление строки состояния"""
        editor = self.get_current_editor()
        if not editor:
            return
            
        text = editor.toPlainText()
        char_count = len(text)
        
        if text:
            line_count = text.count('\n') + 1
        else:
            line_count = 1
            
        cursor = editor.textCursor()
        line = cursor.blockNumber() + 1
        column = cursor.positionInBlock() + 1
        
        # Информация о вкладках
        current = self.tab_widget.currentIndex() + 1
        total = self.tab_widget.count()
        
        self.cursor_label.setText(f"Стр: {line}, Кол: {column}")
        self.char_count_label.setText(f"Символов: {char_count}")
        self.line_count_label.setText(f"Строк: {line_count}")
        self.tab_info_label.setText(f"Вкладка: {current}/{total}")