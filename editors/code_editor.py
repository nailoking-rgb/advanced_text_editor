from PyQt6.QtWidgets import QPlainTextEdit, QTextEdit
from PyQt6.QtCore import Qt, QRect, QTimer
from PyQt6.QtGui import QFontDatabase, QColor, QPainter, QTextFormat, QTextCursor

from editors.line_number_area import LineNumberArea
from spell_check.spell_checker import SpellChecker
from spell_check.spell_highlighter import SpellHighlighter


class CodeEditor(QPlainTextEdit):
    """Текстовое поле с нумерацией строк, подсветкой текущей строки и проверкой орфографии"""

    def __init__(self, parent=None):
        super().__init__(parent)

        # Создаём область для номеров строк
        self.line_number_area = LineNumberArea(self)

        # Цвета по умолчанию (светлая тема)
        self.line_highlight_color = QColor(230, 230, 250)  # Светло-фиолетовый
        self.line_number_bg = QColor(240, 240, 240)  # Светло-серый
        self.line_number_color = QColor(80, 80, 80)  # Тёмно-серый
        self.current_line_number_bg = QColor(220, 220, 220)  # Серый
        self.current_line_number_color = QColor(0, 0, 0)  # Чёрный

        # Подключаем сигналы для обновления области номеров
        self.blockCountChanged.connect(self.update_line_number_area_width)
        self.updateRequest.connect(self.update_line_number_area)
        self.cursorPositionChanged.connect(self.highlight_current_line)

        # Начальная настройка
        self.update_line_number_area_width(0)

        # ОПТИМИЗАЦИЯ: Инициализируем переменную для отслеживания текущей строки
        self._last_line = -1

        self.highlight_current_line()

        # Устанавливаем моноширинный шрифт
        font = QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont)
        font.setPointSize(11)
        self.setFont(font)

        # ----- ПРОВЕРКА ОРФОГРАФИИ -----
        self.spell_checker = SpellChecker()
        self.spell_highlighter = SpellHighlighter(self.document(), self.spell_checker)

        # Подключаем контекстное меню
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self.show_spell_menu)

        # ----- ОПТИМИЗАЦИЯ ПРОИЗВОДИТЕЛЬНОСТИ -----

        # Таймер для тяжёлых операций (проверка орфографии после паузы)
        self.input_timer = QTimer()
        self.input_timer.setSingleShot(True)
        self.input_timer.timeout.connect(self._process_idle_tasks)
        self.pending_input = False

        # Таймер для обновления статистики
        self.stats_timer = QTimer()
        self.stats_timer.setSingleShot(True)
        self.stats_timer.timeout.connect(self._update_stats)

        # Принудительно активируем проверку орфографии при создании
        QTimer.singleShot(100, self._activate_spell_check)

    # ----- МЕТОДЫ ДЛЯ ОПТИМИЗАЦИИ -----

    def _update_stats(self):
        """Обновляет статистику в строке состояния"""
        # Проверяем, видим ли этот редактор
        if not self.isVisible():
            return

        # Находим главное окно и обновляем строку состояния
        parent = self.parent()
        while parent:
            if hasattr(parent, 'status_bar_manager'):
                parent.status_bar_manager.update()
                break
            parent = parent.parent()

    def _process_idle_tasks(self):
        """Выполняется, когда пользователь делает паузу в вводе"""
        if self.pending_input:
            self.pending_input = False
            # Включаем проверку и переподсвечиваем
            if hasattr(self, 'spell_highlighter'):
                self.spell_highlighter.resume_highlighting()
                self.spell_highlighter.force_rehighlight()

    def _activate_spell_check(self):
        """Принудительно активирует проверку орфографии"""
        if hasattr(self, 'spell_highlighter'):
            self.spell_highlighter.resume_highlighting()
            self.spell_highlighter.force_rehighlight()

    def _delayed_spell_check_on(self):
        """Включает проверку орфографии и переподсвечивает текст"""
        if hasattr(self, 'spell_highlighter'):
            self.spell_highlighter.resume_highlighting()
            self.spell_highlighter.force_rehighlight()

    def keyPressEvent(self, event):
        """Обработка нажатий клавиш с полным отключением проверки во время ввода"""

        # Вызываем стандартную обработку (ввод символа)
        super().keyPressEvent(event)

        # ВО ВРЕМЯ ЛЮБОГО ВВОДА - ОТКЛЮЧАЕМ ПРОВЕРКУ ОРФОГРАФИИ
        if hasattr(self, 'spell_highlighter'):
            self.spell_highlighter.pause_highlighting()

        # Если это специальная комбинация (Ctrl+V, Ctrl+X и т.д.)
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            # Если это Ctrl+V (вставка)
            if event.key() == Qt.Key.Key_V:
                # Уже отключили выше, просто планируем включение с большей задержкой
                QTimer.singleShot(1500, self._delayed_spell_check_on)
            else:
                # Другие Ctrl-комбинации (Ctrl+C, Ctrl+X) - включаем проверку через 500 мс
                QTimer.singleShot(500, self._delayed_spell_check_on)
        else:
            # Обычный ввод символов
            # Перезапускаем таймер для включения проверки после паузы
            self.pending_input = True
            if hasattr(self, 'input_timer'):
                self.input_timer.start(1000)  # Через 1 сек после последнего символа

        # Планируем обновление статистики с задержкой
        if hasattr(self, 'stats_timer'):
            self.stats_timer.start(300)

    def insertFromMimeData(self, source):
        """Вставка текста из буфера обмена"""
        # Отключаем проверку
        if hasattr(self, 'spell_highlighter'):
            self.spell_highlighter.pause_highlighting()

        # Вставляем текст
        super().insertFromMimeData(source)

        # Планируем включение проверки
        if hasattr(self, 'spell_highlighter'):
            QTimer.singleShot(1000, self.spell_highlighter.resume_highlighting)
            QTimer.singleShot(1100, self.spell_highlighter.force_rehighlight)

    # ----- МЕТОДЫ ДЛЯ НУМЕРАЦИИ СТРОК -----

    def line_number_area_width(self):
        """Вычисляет необходимую ширину для области номеров строк"""
        digits = 1
        max_num = max(1, self.blockCount())
        while max_num >= 10:
            max_num //= 10
            digits += 1

        space = 10 + self.fontMetrics().horizontalAdvance('9') * digits
        return space

    def resizeEvent(self, event):
        """Обновляет геометрию области номеров при изменении размера"""
        super().resizeEvent(event)

        cr = self.contentsRect()
        self.line_number_area.setGeometry(
            QRect(cr.left(), cr.top(),
                  self.line_number_area_width(), cr.height())
        )

    def lineNumberAreaPaintEvent(self, event):
        """Рисует номера строк в области"""
        painter = QPainter(self.line_number_area)

        # Используем настраиваемые цвета
        painter.fillRect(event.rect(), self.line_number_bg)

        block = self.firstVisibleBlock()
        block_number = block.blockNumber()
        top = round(self.blockBoundingGeometry(block).translated(self.contentOffset()).top())
        bottom = top + round(self.blockBoundingRect(block).height())

        # Определяем текущую строку для подсветки номера
        current_block = self.textCursor().block()

        while block.isValid() and top <= event.rect().bottom():
            if block.isVisible() and bottom >= event.rect().top():
                number = str(block_number + 1)

                # Рисуем номер текущей строки с особыми цветами
                if block == current_block:
                    painter.fillRect(0, top, self.line_number_area.width(),
                                     self.fontMetrics().height(),
                                     self.current_line_number_bg)
                    painter.setPen(self.current_line_number_color)
                    font = painter.font()
                    font.setBold(True)
                    painter.setFont(font)
                else:
                    painter.setPen(self.line_number_color)
                    font = painter.font()
                    font.setBold(False)
                    painter.setFont(font)

                painter.drawText(0, top, self.line_number_area.width() - 5,
                                 self.fontMetrics().height(),
                                 Qt.AlignmentFlag.AlignRight, number)

            block = block.next()
            top = bottom
            bottom = top + round(self.blockBoundingRect(block).height())
            block_number += 1

    def update_line_number_area_width(self, new_block_count):
        """Обновляет ширину области при изменении количества строк"""
        self.setViewportMargins(self.line_number_area_width(), 0, 0, 0)

    def update_line_number_area(self, rect, dy):
        """Обновляет область номеров при прокрутке"""
        if dy:
            self.line_number_area.scroll(0, dy)
        else:
            self.line_number_area.update(0, rect.y(), self.line_number_area.width(), rect.height())

        if rect.contains(self.viewport().rect()):
            self.update_line_number_area_width(0)

    def highlight_current_line(self):
        """Подсвечивает текущую строку"""
        current_line = self.textCursor().blockNumber()

        # Обновляем только если строка действительно изменилась
        if current_line != self._last_line:
            self._last_line = current_line
            extra_selections = []

            if not self.isReadOnly():
                selection = QTextEdit.ExtraSelection()

                # Используем настраиваемый цвет
                selection.format.setBackground(self.line_highlight_color)

                selection.format.setProperty(QTextFormat.Property.FullWidthSelection, True)
                selection.cursor = self.textCursor()
                selection.cursor.clearSelection()
                extra_selections.append(selection)

            self.setExtraSelections(extra_selections)

    # ----- МЕТОДЫ ДЛЯ ПРОВЕРКИ ОРФОГРАФИИ -----

    def show_spell_menu(self, position):
        """Показывает контекстное меню с предложениями по исправлению"""
        cursor = self.textCursor()
        cursor.select(QTextCursor.SelectionType.WordUnderCursor)
        word = cursor.selectedText()

        if (word and self.spell_checker.enabled and
                self.spell_checker.spell and
                not self.spell_checker.check_word(word)):

            menu = self.createStandardContextMenu()

            suggestions = self.spell_checker.suggest_words(word)
            if suggestions:
                menu.addSeparator()
                suggestions_menu = menu.addMenu("🔍 Исправить на")
                for suggestion in suggestions:
                    action = suggestions_menu.addAction(suggestion)
                    action.triggered.connect(
                        lambda checked, s=suggestion: self.replace_word(s)
                    )

            menu.exec(self.viewport().mapToGlobal(position))
        else:
            self.createStandardContextMenu().exec(self.viewport().mapToGlobal(position))

    def replace_word(self, new_word):
        """Заменяет текущее слово на предложенное"""
        cursor = self.textCursor()
        cursor.select(QTextCursor.SelectionType.WordUnderCursor)
        cursor.insertText(new_word)

    def set_spell_check_enabled(self, enabled):
        """Включает/выключает проверку орфографии"""
        self.spell_checker.enabled = enabled
        if enabled:
            self.spell_highlighter.resume_highlighting()
            self.spell_highlighter.force_rehighlight()
        else:
            self.spell_highlighter.pause_highlighting()

    def set_spell_language(self, language):
        """Устанавливает язык проверки"""
        if hasattr(self, 'spell_checker'):
            if self.spell_checker.set_language(language):
                self.spell_highlighter.rehighlight()
                return True
        return False

    def get_spell_checker(self):
        """Возвращает объект проверки орфографии"""
        return self.spell_checker