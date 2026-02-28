from PyQt6.QtGui import QIcon, QColor
from ui.icon_utils import IconUtils


class IconManager:
    """Менеджер для создания иконок"""

    # Словарь с символами для иконок
    ICON_SYMBOLS = {
        "new": "📄",
        "open": "📂",
        "save": "💾",
        "cut": "✂️",
        "copy": "📋",
        "paste": "📌",
        "new_tab": "➕",  # Эмодзи плюс
        "close_tab": "❌",  # Красный крестик-эмодзи
    }

    # Для иконок, где не работают эмодзи, используем запасной вариант
    FALLBACK_SYMBOLS = {
        "new_tab": "+",
        "close_tab": "✕",
    }

    def __init__(self, theme_manager):
        self.theme_manager = theme_manager

    def get_icon(self, action_name, size=24):
        """Возвращает иконку для указанного действия"""

        # Определяем цвет в зависимости от темы
        if self.theme_manager.current_theme == self.theme_manager.DARK:
            color = QColor(255, 255, 255)  # Белый для тёмной темы
        else:
            color = QColor(0, 0, 0)  # Чёрный для светлой темы

        # Получаем символ для иконки
        symbol = self.ICON_SYMBOLS.get(action_name, "?")

        # Создаём иконку
        return IconUtils.create_icon(symbol, color, size)

    def clear_cache(self):
        """Очищает кэш"""
        pass