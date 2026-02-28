from PyQt6.QtWidgets import QToolBar
from PyQt6.QtCore import QTimer

from ui.icon_manager import IconManager


class ToolbarManager:
    """Класс для создания панелей инструментов"""

    def __init__(self, main_window, actions):
        self.main_window = main_window
        self.actions = actions
        self.icon_manager = IconManager(main_window.theme_manager)
        self.toolbars = []

    def create_toolbars(self):
        """Создаёт все панели инструментов"""
        self._create_file_toolbar()
        self._create_edit_toolbar()
        self._create_tabs_toolbar()

    def _create_file_toolbar(self):
        """Создаёт панель инструментов для файловых операций"""
        toolbar = QToolBar("Файл", self.main_window)
        toolbar.setObjectName("FileToolbar")
        toolbar.setMovable(False)

        file_actions = ["new", "open", "save"]

        for action_name in file_actions:
            if action_name in self.actions:
                action = self.actions[action_name]
                action.setIcon(self.icon_manager.get_icon(action_name))
                toolbar.addAction(action)

        self.main_window.addToolBar(toolbar)
        self.toolbars.append(toolbar)

    def _create_edit_toolbar(self):
        """Создаёт панель инструментов для операций правки"""
        toolbar = QToolBar("Правка", self.main_window)
        toolbar.setObjectName("EditToolbar")
        toolbar.setMovable(False)

        edit_actions = ["cut", "copy", "paste"]

        for action_name in edit_actions:
            if action_name in self.actions:
                action = self.actions[action_name]
                action.setIcon(self.icon_manager.get_icon(action_name))
                toolbar.addAction(action)

        self.main_window.addToolBar(toolbar)
        self.toolbars.append(toolbar)

    def _create_tabs_toolbar(self):
        """Создаёт панель инструментов для управления вкладками"""
        toolbar = QToolBar("Вкладки", self.main_window)
        toolbar.setObjectName("TabsToolbar")
        toolbar.setMovable(False)

        tab_actions = ["new_tab", "close_tab"]

        for action_name in tab_actions:
            if action_name in self.actions:
                action = self.actions[action_name]
                action.setIcon(self.icon_manager.get_icon(action_name))
                toolbar.addAction(action)

        self.main_window.addToolBar(toolbar)
        self.toolbars.append(toolbar)

    def refresh_icons(self):
        """Обновляет иконки при смене темы"""
        # Очищаем кэш менеджера иконок
        self.icon_manager.clear_cache()

        # Обновляем иконки для всех действий
        action_names = ["new", "open", "save", "cut", "copy", "paste", "new_tab", "close_tab"]

        for action_name in action_names:
            if action_name in self.actions:
                action = self.actions[action_name]
                action.setIcon(self.icon_manager.get_icon(action_name))

        # Перерисовываем панели
        for toolbar in self.toolbars:
            toolbar.repaint()