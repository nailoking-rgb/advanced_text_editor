from PyQt6.QtGui import QAction


class MenuManager:
    """Класс для создания всех меню главного окна"""
    
    def __init__(self, main_window, tab_widget, theme_manager):
        self.main_window = main_window
        self.tab_widget = tab_widget
        self.theme_manager = theme_manager
        self.actions = {}  # Словарь для хранения всех действий
        
    def create_menus(self):
        """Создаёт все меню"""
        menubar = self.main_window.menuBar()
        
        self._create_file_menu(menubar)
        self._create_edit_menu(menubar)
        self._create_tabs_menu(menubar)
        self._create_view_menu(menubar)
        self._create_format_menu(menubar)
        self._create_help_menu(menubar)
        
        return self.actions
    
    def _create_file_menu(self, menubar):
        """Создаёт меню Файл"""
        file_menu = menubar.addMenu("Файл")
        
        actions = {
            "new": QAction("Новый", self.main_window),
            "open": QAction("Открыть...", self.main_window),
            "save": QAction("Сохранить", self.main_window),
            "save_as": QAction("Сохранить как...", self.main_window),
            "exit": QAction("Выход", self.main_window)
        }
        
        # Добавляем горячие клавиши
        actions["new"].setShortcut("Ctrl+N")
        actions["open"].setShortcut("Ctrl+O")
        actions["save"].setShortcut("Ctrl+S")
        actions["save_as"].setShortcut("Ctrl+Shift+S")
        
        file_menu.addAction(actions["new"])
        file_menu.addAction(actions["open"])
        file_menu.addSeparator()
        file_menu.addAction(actions["save"])
        file_menu.addAction(actions["save_as"])
        file_menu.addSeparator()
        file_menu.addAction(actions["exit"])
        
        self.actions.update(actions)
    
    def _create_edit_menu(self, menubar):
        """Создаёт меню Правка"""
        edit_menu = menubar.addMenu("Правка")
        
        actions = {
            "cut": QAction("Вырезать", self.main_window),
            "copy": QAction("Копировать", self.main_window),
            "paste": QAction("Вставить", self.main_window),
            "select_all": QAction("Выделить всё", self.main_window)
        }
        
        # Добавляем горячие клавиши
        actions["cut"].setShortcut("Ctrl+X")
        actions["copy"].setShortcut("Ctrl+C")
        actions["paste"].setShortcut("Ctrl+V")
        actions["select_all"].setShortcut("Ctrl+A")
        
        edit_menu.addAction(actions["cut"])
        edit_menu.addAction(actions["copy"])
        edit_menu.addAction(actions["paste"])
        edit_menu.addSeparator()
        edit_menu.addAction(actions["select_all"])
        
        self.actions.update(actions)
    
    def _create_tabs_menu(self, menubar):
        """Создаёт меню для управления вкладками"""
        tabs_menu = menubar.addMenu("Вкладки")
        
        actions = {
            "new_tab": QAction("Новая вкладка", self.main_window),
            "close_tab": QAction("Закрыть вкладку", self.main_window),
            "next_tab": QAction("Следующая вкладка", self.main_window),
            "prev_tab": QAction("Предыдущая вкладка", self.main_window)
        }
        
        actions["new_tab"].setShortcut("Ctrl+T")
        actions["close_tab"].setShortcut("Ctrl+W")
        actions["next_tab"].setShortcut("Ctrl+Tab")
        actions["prev_tab"].setShortcut("Ctrl+Shift+Tab")
        
        tabs_menu.addAction(actions["new_tab"])
        tabs_menu.addAction(actions["close_tab"])
        tabs_menu.addSeparator()
        tabs_menu.addAction(actions["next_tab"])
        tabs_menu.addAction(actions["prev_tab"])
        
        self.actions.update(actions)
    
    def _create_view_menu(self, menubar):
        """Создаёт меню Вид"""
        view_menu = menubar.addMenu("Вид")
        
        # Словарь для действий этого меню
        view_actions = {}
        
        # Пункт для темы
        theme_action = QAction("Тёмная тема", self.main_window)
        theme_action.setCheckable(True)
        is_dark = self.theme_manager.get_current_theme() == self.theme_manager.DARK
        theme_action.setChecked(is_dark)
        view_menu.addAction(theme_action)
        view_actions["toggle_theme"] = theme_action
        
        view_menu.addSeparator()
        
        # Подменю для проверки орфографии
        spell_menu = view_menu.addMenu("📝 Проверка орфографии")
        
        # Включение/выключение
        self.spell_toggle = QAction("Включить проверку", self.main_window)
        self.spell_toggle.setCheckable(True)
        self.spell_toggle.setChecked(True)
        spell_menu.addAction(self.spell_toggle)
        view_actions["toggle_spell"] = self.spell_toggle  # ← КЛЮЧЕВОЙ МОМЕНТ
        
        # Выбор языка
        self.language_menu = spell_menu.addMenu("🌐 Язык")
        
        # Добавляем все действия меню Вид в общий словарь
        self.actions.update(view_actions)
        
        return self.actions
    
    def _create_format_menu(self, menubar):
        """Создаёт меню Формат"""
        format_menu = menubar.addMenu("Формат")
        
        actions = {
            "font": QAction("Шрифт...", self.main_window)
        }
        
        actions["font"].setShortcut("Ctrl+Shift+F")
        format_menu.addAction(actions["font"])
        
        self.actions.update(actions)

    def _create_help_menu(self, menubar):
        """Создаёт меню Справка"""
        help_menu = menubar.addMenu("Справка")

        # Добавляем пробелы в конце для расширения
        about_action = QAction("О программе     ", self.main_window)
        about_action.setShortcut("F1")
        help_menu.addAction(about_action)

        self.actions["about"] = about_action
    
    # ----- МЕТОДЫ ДЛЯ РАБОТЫ С МЕНЮ -----
    
    def toggle_spell_check(self, checked):
        """Включает/выключает проверку орфографии"""
        current_tab = self.tab_widget.currentWidget()
        if current_tab and hasattr(current_tab, 'editor'):
            current_tab.editor.set_spell_check_enabled(checked)
        
        # Обновляем текст пункта меню
        self.spell_toggle.setText("Выключить проверку" if checked else "Включить проверку")

    def update_language_menu(self, available_languages, current_language):
        """Обновляет меню выбора языка"""
        self.language_menu.clear()

        for lang in available_languages:
            action = QAction(lang, self.main_window)
            action.setCheckable(True)
            action.setChecked(lang == current_language)
            action.triggered.connect(lambda checked, l=lang: self.change_language(l))
            self.language_menu.addAction(action)
    
    def change_language(self, language):
        """Изменяет язык проверки орфографии"""
        current_tab = self.tab_widget.currentWidget()
        if current_tab and hasattr(current_tab, 'editor'):
            if current_tab.editor.set_spell_language(language):
                # Обновляем галочки в меню
                for action in self.language_menu.actions():
                    action.setChecked(action.text() == language)