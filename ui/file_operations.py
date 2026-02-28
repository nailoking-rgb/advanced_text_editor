from PyQt6.QtWidgets import QFileDialog, QMessageBox, QTabWidget
import os


class FileOperations:
    """Класс для операций с файлами (поддержка вкладок)"""
    
    def __init__(self, main_window, tab_widget):
        self.main_window = main_window
        self.tab_widget = tab_widget
        
    def get_current_tab(self):
        """Возвращает текущую вкладку"""
        current_index = self.tab_widget.currentIndex()
        if current_index >= 0:
            return self.tab_widget.widget(current_index)
        return None
        
    def new_file(self):
        """Создаёт новый файл в новой вкладке"""
        from editors.editor_tab import EditorTab
        
        # Создаём новую вкладку
        tab = EditorTab()
        index = self.tab_widget.addTab(tab, "Новый файл")
        self.tab_widget.setCurrentIndex(index)
        
        # Обновляем заголовок главного окна
        self._update_window_title()
        
    def open_file(self):
        """Открывает файл в новой вкладке"""
        file_path, _ = QFileDialog.getOpenFileName(
            self.main_window, "Открыть файл", "",
            "Python файлы (*.py);;Текстовые файлы (*.txt);;Все файлы (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                
                # Создаём новую вкладку с файлом
                from editors.editor_tab import EditorTab
                tab = EditorTab()
                tab.set_text(content)
                tab.set_file_path(file_path)
                
                # Добавляем вкладку
                file_name = os.path.basename(file_path)
                index = self.tab_widget.addTab(tab, file_name)
                self.tab_widget.setCurrentIndex(index)
                
                # Обновляем заголовок
                self._update_window_title()
                
            except Exception as e:
                QMessageBox.critical(
                    self.main_window, 
                    "Ошибка", 
                    f"Не удалось открыть файл:\n{e}"
                )
                
    def save_file(self):
        """Сохраняет текущий файл"""
        tab = self.get_current_tab()
        if not tab:
            return
            
        if tab.file_path:
            try:
                with open(tab.file_path, 'w', encoding='utf-8') as file:
                    file.write(tab.get_text())
                
                tab.is_modified = False
                self._update_tab_title(tab)
                self._update_window_title()
                
            except Exception as e:
                QMessageBox.critical(
                    self.main_window, 
                    "Ошибка", 
                    f"Не удалось сохранить файл:\n{e}"
                )
        else:
            self.save_file_as()
            
    def save_file_as(self):
        """Сохраняет файл с новым именем"""
        tab = self.get_current_tab()
        if not tab:
            return
            
        file_path, _ = QFileDialog.getSaveFileName(
            self.main_window, "Сохранить файл как", "",
            "Python файлы (*.py);;Текстовые файлы (*.txt);;Все файлы (*)"
        )
        
        if file_path:
            if not file_path.endswith(('.py', '.txt')):
                file_path += '.py'
            
            # Сохраняем файл
            try:
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(tab.get_text())
                
                tab.file_path = file_path
                tab.is_modified = False
                
                # Обновляем название вкладки
                self._update_tab_title(tab)
                self._update_window_title()
                
            except Exception as e:
                QMessageBox.critical(
                    self.main_window, 
                    "Ошибка", 
                    f"Не удалось сохранить файл:\n{e}"
                )
                
    def close_tab(self, index):
        """Закрывает вкладку с проверкой сохранения"""
        tab = self.tab_widget.widget(index)
        
        # Проверяем, сохранён ли файл
        if tab.is_modified:
            file_name = tab.get_file_name()
            reply = QMessageBox.question(
                self.main_window,
                "Сохранение файла",
                f"Файл '{file_name}' был изменён. Сохранить?",
                QMessageBox.StandardButton.Yes | 
                QMessageBox.StandardButton.No | 
                QMessageBox.StandardButton.Cancel
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                # Переключаемся на эту вкладку и сохраняем
                self.tab_widget.setCurrentIndex(index)
                self.save_file()
            elif reply == QMessageBox.StandardButton.Cancel:
                return False  # Не закрываем
        
        # Закрываем вкладку
        self.tab_widget.removeTab(index)
        
        # Если вкладок не осталось, создаём одну пустую
        if self.tab_widget.count() == 0:
            self.new_file()
        else:
            self._update_window_title()
            
        return True
    
    def _update_tab_title(self, tab):
        """Обновляет название вкладки"""
        index = self.tab_widget.indexOf(tab)
        if index >= 0:
            title = tab.get_file_name()
            if tab.is_modified:
                title += " *"
            self.tab_widget.setTabText(index, title)
    
    def _update_window_title(self):
        """Обновляет заголовок главного окна"""
        tab = self.get_current_tab()
        if tab:
            title = f"Мой Текстовый Редактор — {tab.get_file_name()}"
            if tab.is_modified:
                title += " (изменён)"
            self.main_window.setWindowTitle(title)
        else:
            self.main_window.setWindowTitle("Мой Текстовый Редактор")