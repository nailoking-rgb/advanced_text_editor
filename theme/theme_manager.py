import json
import os
from PyQt6.QtWidgets import QApplication, QToolBar
from PyQt6.QtGui import QPalette, QColor, QIcon
from PyQt6.QtCore import QSettings, Qt, QTimer

from theme.styles import LIGHT_STYLE, DARK_STYLE


class ThemeManager:
    """Менеджер для управления темами оформления"""
    
    # Константы для тем
    LIGHT = "light"
    DARK = "dark"
    
    def __init__(self):
        self.current_theme = self.LIGHT
        self.settings = QSettings("MyTextEditor", "Settings")
        
        # Загружаем сохранённую тему
        self.load_theme()
        
    def load_theme(self):
        """Загружает сохранённую тему из настроек"""
        saved_theme = self.settings.value("theme", self.LIGHT)
        self.current_theme = saved_theme
        
    def save_theme(self):
        """Сохраняет текущую тему в настройки"""
        self.settings.setValue("theme", self.current_theme)
        
    def get_current_theme(self):
        """Возвращает текущую тему"""
        return self.current_theme
        
    def toggle_theme(self):
        """Переключает тему"""
        if self.current_theme == self.LIGHT:
            self.current_theme = self.DARK
        else:
            self.current_theme = self.LIGHT
            
        self.save_theme()
        return self.current_theme
        
    def apply_theme(self, app, main_window):
        """Применяет текущую тему ко всему приложению"""
        
        if self.current_theme == self.LIGHT:
            # Светлая тема
            app.setStyleSheet(LIGHT_STYLE)
            
            # Настраиваем палитру для светлой темы
            palette = QPalette()
            palette.setColor(QPalette.ColorRole.Window, QColor(240, 240, 240))
            palette.setColor(QPalette.ColorRole.WindowText, QColor(0, 0, 0))
            palette.setColor(QPalette.ColorRole.Base, QColor(255, 255, 255))
            palette.setColor(QPalette.ColorRole.AlternateBase, QColor(245, 245, 245))
            palette.setColor(QPalette.ColorRole.Text, QColor(0, 0, 0))
            palette.setColor(QPalette.ColorRole.Button, QColor(240, 240, 240))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor(0, 0, 0))
            palette.setColor(QPalette.ColorRole.Highlight, QColor(0, 120, 215))
            palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))
            app.setPalette(palette)
            
            # Обновляем цвета редактора для светлой темы
            self._apply_light_editor_colors(main_window)
            
        else:
            # Тёмная тема
            app.setStyleSheet(DARK_STYLE)
            
            # Настраиваем палитру для тёмной темы
            palette = QPalette()
            palette.setColor(QPalette.ColorRole.Window, QColor(43, 43, 43))
            palette.setColor(QPalette.ColorRole.WindowText, QColor(255, 255, 255))
            palette.setColor(QPalette.ColorRole.Base, QColor(30, 30, 30))
            palette.setColor(QPalette.ColorRole.AlternateBase, QColor(43, 43, 43))
            palette.setColor(QPalette.ColorRole.Text, QColor(255, 255, 255))
            palette.setColor(QPalette.ColorRole.Button, QColor(60, 60, 60))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
            palette.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
            palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))
            
            # Для тёмной темы инвертируем некоторые цвета
            palette.setColor(QPalette.ColorRole.Light, QColor(80, 80, 80))
            palette.setColor(QPalette.ColorRole.Midlight, QColor(70, 70, 70))
            palette.setColor(QPalette.ColorRole.Dark, QColor(30, 30, 30))
            palette.setColor(QPalette.ColorRole.Mid, QColor(50, 50, 50))
            palette.setColor(QPalette.ColorRole.Shadow, QColor(20, 20, 20))
            
            app.setPalette(palette)
            
            # Обновляем цвета редактора для тёмной темы
            self._apply_dark_editor_colors(main_window)
        
        # Обновляем подсветку текущей строки во всех редакторах
        self._refresh_current_line_highlight(main_window)
        
        # Обновляем иконки
        if hasattr(main_window, 'toolbar_manager'):
            main_window.toolbar_manager.refresh_icons()
        
        # Обновляем интерфейс
        app.processEvents()
        main_window.repaint()
        main_window.update()
    
    def _refresh_current_line_highlight(self, main_window):
        """Принудительно обновляет подсветку текущей строки во всех редакторах"""
        for i in range(main_window.tab_widget.count()):
            tab = main_window.tab_widget.widget(i)
            if hasattr(tab, 'editor'):
                editor = tab.editor
                # Сбрасываем кэш строки, чтобы принудительно обновить подсветку
                if hasattr(editor, '_last_line'):
                    editor._last_line = -1
                editor.highlight_current_line()
                editor.repaint()
    
    def _apply_light_editor_colors(self, main_window):
        """Применяет цвета для светлой темы к редактору"""
        from PyQt6.QtGui import QColor
        
        line_highlight_color = QColor(230, 230, 250)  # Светло-фиолетовый
        line_number_bg = QColor(240, 240, 240)  # Светло-серый
        line_number_color = QColor(80, 80, 80)  # Тёмно-серый
        current_line_number_bg = QColor(220, 220, 220)  # Серый
        current_line_number_color = QColor(0, 0, 0)  # Чёрный
        
        self._update_editor_colors(
            main_window, 
            line_highlight_color,
            line_number_bg,
            line_number_color,
            current_line_number_bg,
            current_line_number_color
        )
    
    def _apply_dark_editor_colors(self, main_window):
        """Применяет цвета для тёмной темы к редактору"""
        from PyQt6.QtGui import QColor
        
        line_highlight_color = QColor(60, 60, 70)  # Тёмно-серый с синевой
        line_number_bg = QColor(37, 37, 38)  # Тёмно-серый фон для номеров
        line_number_color = QColor(150, 150, 150)  # Светло-серый для номеров
        current_line_number_bg = QColor(80, 80, 90)  # Выделение текущего номера
        current_line_number_color = QColor(255, 255, 255)  # Белый для текущего номера
        
        self._update_editor_colors(
            main_window, 
            line_highlight_color,
            line_number_bg,
            line_number_color,
            current_line_number_bg,
            current_line_number_color
        )
    
    def _update_editor_colors(self, main_window, highlight_color, 
                              line_bg, line_color, current_bg, current_color):
        """Обновляет цвета во всех редакторах"""
        for i in range(main_window.tab_widget.count()):
            tab = main_window.tab_widget.widget(i)
            if hasattr(tab, 'editor'):
                editor = tab.editor
                
                # Обновляем цвет подсветки текущей строки
                editor.line_highlight_color = highlight_color
                
                # Обновляем цвета для области номеров строк
                if hasattr(editor, 'line_number_area'):
                    editor.line_number_bg = line_bg
                    editor.line_number_color = line_color
                    editor.current_line_number_bg = current_bg
                    editor.current_line_number_color = current_color
                
                # Принудительно обновляем цвета текста
                if self.current_theme == self.LIGHT:
                    editor.setStyleSheet("""
                        QPlainTextEdit {
                            background-color: #ffffff;
                            color: #000000;
                        }
                    """)
                else:
                    editor.setStyleSheet("""
                        QPlainTextEdit {
                            background-color: #1e1e1e;
                            color: #d4d4d4;
                        }
                    """)
                
                # Сбрасываем кэш строки для принудительного обновления
                if hasattr(editor, '_last_line'):
                    editor._last_line = -1
                
                editor.repaint()
                if hasattr(editor, 'line_number_area'):
                    editor.line_number_area.repaint()