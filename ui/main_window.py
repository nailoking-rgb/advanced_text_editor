from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QTabWidget,
    QMessageBox, QApplication, QToolBar
)
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import QTimer

from editors.editor_tab import EditorTab
from ui.menus import MenuManager
from ui.toolbars import ToolbarManager
from ui.status_bar import StatusBarManager
from ui.file_operations import FileOperations
from ui.dialogs import DialogManager
from theme.theme_manager import ThemeManager


class TextEditor(QMainWindow):
    """Главное окно текстового редактора с поддержкой вкладок и тем"""
    
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Мой Текстовый Редактор")
        self.setGeometry(100, 100, 900, 700)

        # Создаём менеджер тем
        self.theme_manager = ThemeManager()
        
        # Создаём центральный виджет
        self._setup_central_widget()
        
        # Создаём менеджеры для разных функций
        self._setup_managers()
        
        # Создаём меню, панели и строку состояния
        self._setup_ui()
        
        # Применяем сохранённую тему
        self.theme_manager.apply_theme(QApplication.instance(), self)
        
        # Создаём первую вкладку
        self.file_ops.new_file()
        
        # Подключаем сигналы
        self._connect_signals()
        
        # Обновляем меню языков после создания первой вкладки
        QTimer.singleShot(200, self._update_language_menu)

    def _setup_central_widget(self):
        """Настраивает центральный виджет"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Создаём виджет вкладок
        self.tab_widget = QTabWidget()
        self.tab_widget.setTabsClosable(True)
        self.tab_widget.tabCloseRequested.connect(self._on_tab_close_requested)
        layout.addWidget(self.tab_widget)

    def _setup_managers(self):
        """Создаёт менеджеры для разных функций"""
        self.file_ops = FileOperations(self, self.tab_widget)
        self.dialog_manager = DialogManager(self, self.tab_widget)
        self.menu_manager = MenuManager(self, self.tab_widget, self.theme_manager)
        self.status_bar_manager = StatusBarManager(self, self.tab_widget)

    def _setup_ui(self):
        """Создаёт все элементы интерфейса"""
        # Создаём меню и получаем действия
        actions = self.menu_manager.create_menus()
        
        # Подключаем действия к функциям
        self._connect_actions(actions)
        
        # Создаём панели инструментов
        self.toolbar_manager = ToolbarManager(self, actions)
        self.toolbar_manager.create_toolbars()
        
        # Создаём строку состояния
        self.status_bar_manager.create_status_bar()

    def _connect_actions(self, actions):
        """Подключает действия меню к соответствующим функциям"""
        # Файл
        actions["new"].triggered.connect(self.file_ops.new_file)
        actions["open"].triggered.connect(self.file_ops.open_file)
        actions["save"].triggered.connect(self.file_ops.save_file)
        actions["save_as"].triggered.connect(self.file_ops.save_file_as)
        actions["exit"].triggered.connect(self.close)
        
        # Правка
        self._connect_edit_actions(actions)
        
        # Вкладки
        actions["new_tab"].triggered.connect(self.file_ops.new_file)
        actions["close_tab"].triggered.connect(
            lambda: self._on_tab_close_requested(self.tab_widget.currentIndex())
        )
        actions["next_tab"].triggered.connect(self._next_tab)
        actions["prev_tab"].triggered.connect(self._prev_tab)
        
        # Вид
        actions["toggle_theme"].triggered.connect(self._toggle_theme)
        actions["toggle_spell"].triggered.connect(self._toggle_spell_check)
        
        # Формат
        actions["font"].triggered.connect(
            lambda: self.dialog_manager.show_font_dialog(
                self._get_current_editor()
            )
        )
        
        # Справка
        actions["about"].triggered.connect(self.dialog_manager.show_about_dialog)

    def _connect_edit_actions(self, actions):
        """Подключает действия правки к текущему редактору"""
        def get_current_editor():
            tab = self.tab_widget.currentWidget()
            return tab.editor if tab else None
        
        def cut():
            editor = get_current_editor()
            if editor: editor.cut()
            
        def copy():
            editor = get_current_editor()
            if editor: editor.copy()
            
        def paste():
            editor = get_current_editor()
            if editor: editor.paste()
            
        def select_all():
            editor = get_current_editor()
            if editor: editor.selectAll()
        
        actions["cut"].triggered.connect(cut)
        actions["copy"].triggered.connect(copy)
        actions["paste"].triggered.connect(paste)
        actions["select_all"].triggered.connect(select_all)

    def _connect_signals(self):
        """Подключает сигналы редактора к обработчикам"""
        self.tab_widget.currentChanged.connect(self._on_tab_changed)

    def _on_tab_changed(self, index):
        """Вызывается при смене вкладки"""
        self.status_bar_manager.update()
        self._update_window_title()
        self._update_language_menu()

    def _on_tab_close_requested(self, index):
        """Вызывается при запросе закрытия вкладки"""
        self.file_ops.close_tab(index)

    def _next_tab(self):
        """Переключается на следующую вкладку"""
        current = self.tab_widget.currentIndex()
        if current < self.tab_widget.count() - 1:
            self.tab_widget.setCurrentIndex(current + 1)
        else:
            self.tab_widget.setCurrentIndex(0)

    def _prev_tab(self):
        """Переключается на предыдущую вкладку"""
        current = self.tab_widget.currentIndex()
        if current > 0:
            self.tab_widget.setCurrentIndex(current - 1)
        else:
            self.tab_widget.setCurrentIndex(self.tab_widget.count() - 1)

    def _get_current_editor(self):
        """Возвращает редактор текущей вкладки"""
        tab = self.tab_widget.currentWidget()
        return tab.editor if tab else None

    def _update_window_title(self):
        """Обновляет заголовок окна"""
        tab = self.tab_widget.currentWidget()
        if tab:
            title = f"Мой Текстовый Редактор — {tab.get_file_name()}"
            if tab.is_modified:
                title += " (изменён)"
            self.setWindowTitle(title)
        else:
            self.setWindowTitle("Мой Текстовый Редактор")
    
    # ----- МЕТОДЫ ДЛЯ УПРАВЛЕНИЯ ТЕМОЙ -----
    
    def _toggle_theme(self):
        """Переключает тему оформления"""
        new_theme = self.theme_manager.toggle_theme()
        
        actions = self.menu_manager.actions
        if "toggle_theme" in actions:
            actions["toggle_theme"].setChecked(new_theme == self.theme_manager.DARK)
        
        self.theme_manager.apply_theme(QApplication.instance(), self)
    
    # ----- МЕТОДЫ ДЛЯ ПРОВЕРКИ ОРФОГРАФИИ -----
    
    def _toggle_spell_check(self, checked):
        """Включает/выключает проверку орфографии"""
        editor = self._get_current_editor()
        if editor:
            editor.set_spell_check_enabled(checked)
            
            actions = self.menu_manager.actions
            if "toggle_spell" in actions:
                actions["toggle_spell"].setText(
                    "Выключить проверку" if checked else "Включить проверку"
                )

    def _update_language_menu(self):
        """Обновляет меню выбора языка"""
        editor = self._get_current_editor()
        if editor and hasattr(editor, 'get_spell_checker'):
            spell_checker = editor.get_spell_checker()
            available = spell_checker.get_available_languages()
            current = spell_checker.get_current_language()
            self.menu_manager.update_language_menu(available, current)

    def change_language(self, language):
        """Изменяет язык проверки орфографии"""
        editor = self._get_current_editor()
        if editor and hasattr(editor, 'set_spell_language'):
            if editor.set_spell_language(language):
                self._update_language_menu()