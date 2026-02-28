from PyQt6.QtWidgets import QMessageBox, QFontDialog


class DialogManager:
    """Класс для управления диалогами"""
    
    def __init__(self, main_window, tab_widget):
        self.main_window = main_window
        self.tab_widget = tab_widget
        
    def show_about_dialog(self):
        """Показывает диалог 'О программе'"""
        # Определяем текущую тему для эмодзи
        current_theme = self.main_window.theme_manager.get_current_theme()
        theme_emoji = "🌙" if current_theme == "dark" else "☀️"
        
        QMessageBox.about(
            self.main_window,
            "О программе",
            "Мой Текстовый Редактор\n\n"
            "Версия: 5.0\n"
            "Создан с помощью PyQt6\n\n"
            "✨ Возможности:\n"
            "• Подсветка синтаксиса Python\n"
            "• Нумерация строк\n"
            "• Подсветка текущей строки\n"
            "• Работа с вкладками (Ctrl+T)\n"
            "• Панель инструментов\n"
            "• Строка состояния\n"
            "• Светлая и тёмная темы (Ctrl+Shift+T)\n"
            "• Проверка орфографии\n"
            "• Сохранение настроек\n\n"
            "📝 Нажмите F1 для справки"
        )
        
    def show_font_dialog(self, editor):
        """Показывает диалог выбора шрифта"""
        if not editor:
            QMessageBox.warning(
                self.main_window,
                "Предупреждение",
                "Нет активной вкладки с редактором!"
            )
            return
            
        current_font = editor.font()
        font, ok = QFontDialog.getFont(
            current_font, 
            self.main_window, 
            "Выберите шрифт"
        )
        
        if ok:
            editor.setFont(font)