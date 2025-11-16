from PySide6.QtWidgets import (
    QDialog, QLineEdit, QFormLayout,
    QDialogButtonBox, QComboBox
)


class PlatformDialog(QDialog):
    def __init__(self, name="", usage="", url="", category="", parent=None):
        super().__init__(parent)
        self.setWindowTitle("AI Platform")

        layout = QFormLayout(self)

        self.name_edit = QLineEdit(name)
        self.usage_edit = QLineEdit(usage)
        self.url_edit = QLineEdit(url)

        self.category_combo = QComboBox()
        categories = ["LLM", "Image", "Video", "Audio", "Coding", "Search", "Other"]
        self.category_combo.addItems(categories)

        if category:
            idx = self.category_combo.findText(category)
            if idx >= 0:
                self.category_combo.setCurrentIndex(idx)

        layout.addRow("Platform Name:", self.name_edit)
        layout.addRow("Usage:", self.usage_edit)
        layout.addRow("Website URL:", self.url_edit)
        layout.addRow("Category:", self.category_combo)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def get_data(self):
        return (
            self.name_edit.text().strip(),
            self.usage_edit.text().strip(),
            self.url_edit.text().strip(),
            self.category_combo.currentText().strip()
        )
