import sys
from PyQt6.QtWidgets import QApplication

# Импортируем напрямую из модуля, а не из пакета
from ui.main_window import TextEditor


def main():
    """Точка входа в программу"""
    app = QApplication(sys.argv)
    app.setApplicationName("Мой Текстовый Редактор")
    app.setOrganizationName("MyTextEditor")

    editor = TextEditor()
    editor.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()