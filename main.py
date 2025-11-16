import sys
import ctypes
from PySide6.QtWidgets import QApplication
from ui_main import GadgetUI
from tray import Tray
from desktop_attach import attach_to_desktop


def force_on_top(widget):
    hwnd = int(widget.winId())
    ctypes.windll.user32.SetWindowPos(
        hwnd, -1, 0, 0, 0, 0,
        0x0001 | 0x0002
    )
def send_to_desktop(widget):
    hwnd = int(widget.winId())
    HWND_BOTTOM = 1

    ctypes.windll.user32.SetWindowPos(
        hwnd,
        HWND_BOTTOM,
        0, 0, 0, 0,
        0x0001 | 0x0002   # SWP_NOSIZE | SWP_NOMOVE
    )

def main():
    app = QApplication(sys.argv)

    widget = GadgetUI()
    tray = Tray(widget)

    widget.show()
    attach_to_desktop(widget)

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
