from PySide6.QtWidgets import QSystemTrayIcon, QMenu
from PySide6.QtGui import QAction, QIcon


class Tray:
    def __init__(self, widget):
        self.widget = widget

        self.tray = QSystemTrayIcon()
        self.tray.setIcon(QIcon.fromTheme("applications-system"))
        self.tray.setVisible(True)

        menu = QMenu()
        toggle = QAction("Show / Hide")
        quit_app = QAction("Quit")

        toggle.triggered.connect(self.toggle)
        quit_app.triggered.connect(self.widget.close)

        menu.addAction(toggle)
        menu.addAction(quit_app)

        self.tray.setContextMenu(menu)

    def toggle(self):
        if self.widget.isVisible():
            self.widget.hide()
        else:
            self.widget.show()
            self.widget.fade_in()
