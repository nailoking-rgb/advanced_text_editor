# Светлая тема
LIGHT_STYLE = """
/* Стили для главного окна */
QMainWindow {
    background-color: #f0f0f0;
}

/* Стили для меню */
QMenuBar {
    background-color: #f0f0f0;
    color: #000000;
}

QMenuBar::item:selected {
    background-color: #c0c0c0;
}

QMenu {
    background-color: #f0f0f0;
    color: #000000;
    border: 1px solid #c0c0c0;
}

QMenu::item:selected {
    background-color: #c0c0c0;
}

/* Стили для панелей инструментов */
QToolBar {
    background-color: #f0f0f0;
    border: none;
    spacing: 3px;
}

QToolButton {
    background-color: transparent;
    border: none;
    padding: 3px;
}

QToolButton:hover {
    background-color: #c0c0c0;
    border-radius: 3px;
}

/* Стили для строки состояния */
QStatusBar {
    background-color: #f0f0f0;
    color: #000000;
    border-top: 1px solid #c0c0c0;
}

/* Стили для вкладок */
QTabWidget::pane {
    border: 1px solid #c0c0c0;
    background-color: #ffffff;
}

QTabBar::tab {
    background-color: #e0e0e0;
    color: #000000;
    padding: 5px 10px;
    margin-right: 2px;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
}

QTabBar::tab:selected {
    background-color: #ffffff;
    border-bottom-color: #ffffff;
}

QTabBar::tab:hover:!selected {
    background-color: #d0d0d0;
}

/* Стили для диалогов */
QDialog {
    background-color: #f0f0f0;
}

QPushButton {
    background-color: #e0e0e0;
    color: #000000;
    border: 1px solid #c0c0c0;
    padding: 5px 15px;
    border-radius: 3px;
}

QPushButton:hover {
    background-color: #d0d0d0;
}

QPushButton:pressed {
    background-color: #c0c0c0;
}

QLabel {
    color: #000000;
}
"""

# Тёмная тема
DARK_STYLE = """
/* Стили для главного окна */
QMainWindow {
    background-color: #2b2b2b;
}

/* Стили для меню */
QMenuBar {
    background-color: #2b2b2b;
    color: #ffffff;
}

QMenuBar::item:selected {
    background-color: #3c3c3c;
}

QMenu {
    background-color: #2b2b2b;
    color: #ffffff;
    border: 1px solid #3c3c3c;
}

QMenu::item:selected {
    background-color: #3c3c3c;
}

QMenu::item:disabled {
    color: #808080;
}

/* Стили для панелей инструментов */
QToolBar {
    background-color: #2b2b2b;
    border: none;
    spacing: 3px;
}

QToolBar::separator {
    background-color: #3c3c3c;
    width: 1px;
    height: 1px;
    margin: 3px;
}

QToolButton {
    background-color: transparent;
    border: none;
    padding: 3px;
    color: #ffffff;
}

QToolButton:hover {
    background-color: #3c3c3c;
    border-radius: 3px;
}

QToolButton:pressed {
    background-color: #4c4c4c;
}

/* Стили для строки состояния */
QStatusBar {
    background-color: #2b2b2b;
    color: #ffffff;
    border-top: 1px solid #3c3c3c;
}

QStatusBar QLabel {
    color: #ffffff;
    padding: 2px 5px;
}

/* Стили для вкладок */
QTabWidget::pane {
    border: 1px solid #3c3c3c;
    background-color: #1e1e1e;
}

QTabBar::tab {
    background-color: #3c3c3c;
    color: #ffffff;
    padding: 5px 10px;
    margin-right: 2px;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
}

QTabBar::tab:selected {
    background-color: #1e1e1e;
    border-bottom-color: #1e1e1e;
}

QTabBar::tab:hover:!selected {
    background-color: #4c4c4c;
}

/* Стили для текстового редактора - через QPlainTextEdit */
QPlainTextEdit {
    background-color: #1e1e1e;
    color: #d4d4d4;
    selection-background-color: #264f78;
    selection-color: #ffffff;
    border: none;
}

/* Стили для скроллбаров */
QScrollBar:vertical {
    background-color: #2b2b2b;
    width: 14px;
    border: none;
}

QScrollBar::handle:vertical {
    background-color: #4c4c4c;
    min-height: 20px;
    border-radius: 7px;
    margin: 2px;
}

QScrollBar::handle:vertical:hover {
    background-color: #5c5c5c;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    border: none;
    background: none;
}

QScrollBar:horizontal {
    background-color: #2b2b2b;
    height: 14px;
    border: none;
}

QScrollBar::handle:horizontal {
    background-color: #4c4c4c;
    min-width: 20px;
    border-radius: 7px;
    margin: 2px;
}

QScrollBar::handle:horizontal:hover {
    background-color: #5c5c5c;
}

/* Стили для диалогов */
QDialog {
    background-color: #2b2b2b;
}

QDialog QLabel {
    color: #ffffff;
}

QPushButton {
    background-color: #3c3c3c;
    color: #ffffff;
    border: 1px solid #4c4c4c;
    padding: 5px 15px;
    border-radius: 3px;
    min-width: 80px;
}

QPushButton:hover {
    background-color: #4c4c4c;
}

QPushButton:pressed {
    background-color: #5c5c5c;
}

QPushButton:default {
    background-color: #0e639c;
    border: 1px solid #0e639c;
}

QPushButton:default:hover {
    background-color: #1177bb;
}

QLineEdit {
    background-color: #3c3c3c;
    color: #ffffff;
    border: 1px solid #4c4c4c;
    padding: 3px;
    selection-background-color: #264f78;
}

QLineEdit:focus {
    border: 1px solid #0e639c;
}

QComboBox {
    background-color: #3c3c3c;
    color: #ffffff;
    border: 1px solid #4c4c4c;
    padding: 3px;
    min-height: 20px;
}

QComboBox:hover {
    background-color: #4c4c4c;
}

QComboBox::drop-down {
    border: none;
    width: 20px;
}

QComboBox::down-arrow {
    image: none;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 5px solid #ffffff;
    width: 0;
    height: 0;
    margin-right: 5px;
}

QComboBox QAbstractItemView {
    background-color: #3c3c3c;
    color: #ffffff;
    border: 1px solid #4c4c4c;
    selection-background-color: #264f78;
}

/* Стили для сообщений */
QMessageBox {
    background-color: #2b2b2b;
}

QMessageBox QLabel {
    color: #ffffff;
    min-width: 300px;
}

QMessageBox QPushButton {
    min-width: 80px;
}
"""