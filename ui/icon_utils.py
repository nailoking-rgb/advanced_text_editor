from PyQt6.QtGui import QIcon, QPixmap, QPainter, QColor, QFont
from PyQt6.QtCore import Qt


class IconUtils:
    """Утилиты для создания иконок"""

    @staticmethod
    def create_icon(symbol, color, size=24):
        """
        Создаёт иконку из символа

        Args:
            symbol: Символ для отображения (например, "📄", "+", "✕")
            color: QColor для символа
            size: Размер иконки в пикселях

        Returns:
            QIcon: Готовая иконка
        """
        # Создаём пустое изображение
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.GlobalColor.transparent)

        # Создаём художника для рисования
        painter = QPainter(pixmap)
        painter.setPen(color)

        # Настраиваем шрифт
        font = QFont("Segoe UI", size - 8)
        painter.setFont(font)

        # Рисуем символ по центру
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, symbol)
        painter.end()

        return QIcon(pixmap)