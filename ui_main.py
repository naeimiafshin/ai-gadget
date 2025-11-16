import webbrowser
import ctypes

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem,
    QPushButton, QLineEdit, QAbstractItemView, QApplication, QLabel
)
from PySide6.QtCore import Qt, QPropertyAnimation
from PySide6.QtGui import QFont

from data_manager import DataManager
from dialogs import PlatformDialog
from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout, QHBoxLayout
from PySide6.QtGui import QPixmap, QEnterEvent
from PySide6.QtCore import Qt, QSize
import ctypes

from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout, QHBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

class CardWidget(QWidget):
    def __init__(self, icon_path, title, usage):
        super().__init__()

        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(12)

        # Icon
        icon_label = QLabel()
        pixmap = QPixmap(icon_path).scaled(
            40, 40,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        icon_label.setPixmap(pixmap)

        # Text (ONE LABEL ONLY)
        text_label = QLabel()
        html = f"""
        <div style='font-size:17px; font-weight:bold; margin-bottom:6px;'>{title}</div>
        <div style='font-size:14px; color:#444;'>{usage}</div>
        """
        text_label.setText(html)
        text_label.setWordWrap(True)
        text_label.setStyleSheet("background: transparent;")

        layout.addWidget(icon_label)
        layout.addWidget(text_label)

        # White Card
        self.setStyleSheet("""
            QWidget {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #ccc;
            }
        """)

    # Hover
    def enterEvent(self, event):
        self.setStyleSheet("""
            QWidget {
                background-color: #f1f1f1;
                border-radius: 12px;
                border: 1px solid #aaa;
            }
        """)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setStyleSheet("""
            QWidget {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #ccc;
            }
        """)
        super().leaveEvent(event)


class GadgetUI(QWidget):
    def __init__(self):
        super().__init__()

        self.drag_position = None
        self.data = DataManager.load()
        self.always_on_top = True  # default ON

        # Window: normal (نه Tool) برای سازگاری با ویندوز
        # Frameless را بعداً می‌توانیم اضافه کنیم؛ فعلاً ساده نگه می‌داریم
        self.setWindowFlags(Qt.Window)

        self.setup_ui()
        self.responsive_resize()
        self.position_window()
        self.refresh_table()

        # اعمال حالت always-on-top با WinAPI
        self.apply_topmost()
        print("Columns:", self.table.columnCount())
        print("Rows:", self.table.rowCount())
        # Frameless + Always on Top Gadget
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.show()  # VERY IMPORTANT

    # -----------------------------
    # Responsive size
    # -----------------------------
    def responsive_resize(self):
        screen = QApplication.primaryScreen().availableGeometry()
        width = int(screen.width() / 5)   # 1/5 width
        height = screen.height()          # full height above taskbar
        self.resize(width, height)

    # -----------------------------
    # UI
    # -----------------------------
    def setup_ui(self):
        self.setFont(QFont("Segoe UI", 11))

        main = QVBoxLayout(self)
        main.setContentsMargins(12, 12, 12, 12)

        # Search
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("Search...")
        self.search_edit.textChanged.connect(self.apply_search)
        main.addWidget(self.search_edit)

        # Table (3 columns – no URL column)
        self.table = QTableWidget(0, 1)
        self.table.setHorizontalHeaderLabels(["AI Platform"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.verticalHeader().setDefaultSectionSize(70)
        self.table.cellDoubleClicked.connect(self.open_item)

        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #20232a;
                border: none;
            }
            QTableWidget::item {
                background-color: transparent;
                border: none;
            }
        """)

        main.addWidget(self.table)

        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)

        add_btn = QPushButton("Add")
        edit_btn = QPushButton("Edit")
        delete_btn = QPushButton("Delete")

        # Standard button sizes
        add_btn.setFixedHeight(36)
        edit_btn.setFixedHeight(36)
        delete_btn.setFixedHeight(36)

        btn_layout.addWidget(add_btn)
        btn_layout.addWidget(edit_btn)
        btn_layout.addWidget(delete_btn)

        main.addLayout(btn_layout)

        add_btn.clicked.connect(self.add_item)
        edit_btn.clicked.connect(self.edit_item)
        delete_btn.clicked.connect(self.delete_item)

        # main style
        self.setStyleSheet("""
            QWidget {
                background-color: #20232a;
                color: white;
                border-radius: 14px;
            }
            QLineEdit {
                background-color: #2d313a;
                padding: 10px;
                border-radius: 8px;
                color: white;
            }
            QPushButton {
                background-color: #2F4061;   /* Dark Blue */
                padding: 8px 16px;
                border-radius: 6px;
                color: white;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0d3575;   /* darker hover */
            }
            QPushButton:pressed {
                background-color: #092a5a;
            }
        """)

    # -----------------------------
    # Position window (right, above taskbar)
    # -----------------------------
    def position_window(self):
        screen = QApplication.primaryScreen().availableGeometry()
        x = screen.right() - self.width()
        y = screen.top()
        self.move(x, y)

    # -----------------------------
    # Fade-in (optional)
    # -----------------------------
    def fade_in(self):
        anim = QPropertyAnimation(self, b"windowOpacity")
        anim.setDuration(500)
        anim.setStartValue(0)
        anim.setEndValue(1)
        anim.start()

    # -----------------------------
    # Drag window
    # -----------------------------
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if self.drag_position:
            diff = event.globalPosition().toPoint() - self.drag_position
            self.move(self.pos() + diff)
            self.drag_position = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event):
        self.drag_position = None

    # -----------------------------
    # Table operations
    # -----------------------------
    def refresh_table(self):
        self.table.setRowCount(0)
        for item in self.data:
            self.add_row(item)

    from PySide6.QtWidgets import QLabel

    from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout

    from PySide6.QtWidgets import QLabel

    from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout

    def add_row(self, item):
        r = self.table.rowCount()
        self.table.insertRow(r)

        # Two-line HTML text
        html = (
            f"<div style='font-size:16px; font-weight:bold; margin-bottom:6px;'>{item['name']}</div>"
            f"<div style='font-size:14px; color:#555;'>{item['usage']}</div>"
        )

        # ---- Wrapper widget for spacing ----
        wrapper = QWidget()
        wrapper_layout = QVBoxLayout(wrapper)
        wrapper_layout.setContentsMargins(0, 0, 0, 4)  # bottom spacing between cards

        label = QLabel()
        label.setText(html)
        label.setWordWrap(True)
        label.setStyleSheet("""
            QLabel {
                background-color: #ffffff;
                color: black;
                border: 1px solid #cccccc;
                border-radius: 10px;
                padding: 10px;
            }
        """)

        wrapper_layout.addWidget(label)

        self.table.setCellWidget(r, 0, wrapper)
        self.table.setRowHeight(r, 80)

    def save(self):
        DataManager.save(self.data)

    # -----------------------------
    # CRUD
    # -----------------------------
    def add_item(self):
        dialog = PlatformDialog()
        if dialog.exec():
            name, usage, url, category = dialog.get_data()
            self.data.append({
                "name": name,
                "usage": usage,
                "url": url,
                "category": category
            })
            self.refresh_table()
            self.save()

    def edit_item(self):
        row = self.table.currentRow()
        if row < 0:
            return

        current = self.data[row]
        dialog = PlatformDialog(
            current["name"],
            current["usage"],
            current["url"],
            current["category"]
        )

        if dialog.exec():
            name, usage, url, category = dialog.get_data()
            current.update({
                "name": name,
                "usage": usage,
                "url": url,
                "category": category
            })
            self.refresh_table()
            self.save()

    def delete_item(self):
        row = self.table.currentRow()
        if row < 0:
            return

        self.data.pop(row)
        self.refresh_table()
        self.save()

    # -----------------------------
    # Search
    # -----------------------------
    def apply_search(self):
        keyword = self.search_edit.text().lower().strip()
        self.table.setRowCount(0)
        for item in self.data:
            if keyword in item["name"].lower():
                self.add_row(item)

    # -----------------------------
    # Open on double click
    # -----------------------------
    def open_item(self, row, col):
        url = self.data[row]["url"]
        webbrowser.open(url)

    # -----------------------------
    # Always-on-top with WinAPI
    # -----------------------------
    def apply_topmost(self):
        hwnd = int(self.winId())
        flags = 0x0001 | 0x0002  # SWP_NOMOVE | SWP_NOSIZE

        if self.always_on_top:
            # HWND_TOPMOST = -1
            ctypes.windll.user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, flags)
        else:
            # HWND_NOTOPMOST = -2
            ctypes.windll.user32.SetWindowPos(hwnd, -2, 0, 0, 0, 0, flags)
