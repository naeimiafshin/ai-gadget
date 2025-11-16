import ctypes
from ctypes import wintypes

def attach_to_desktop(widget):
    hwnd = int(widget.winId())

    # Find the Progman window (desktop manager)
    progman = ctypes.windll.user32.FindWindowW("Progman", None)

    # Send a message to spawn WorkerW where desktop icons live
    ctypes.windll.user32.SendMessageTimeoutW(
        progman,
        0x052C,
        0,
        0,
        0,
        1000,
        ctypes.byref(ctypes.c_ulong())
    )

    # Find the new WorkerW
    desktop_hwnd = None

    def enum_windows_proc(hwnd, lParam):
        p = ctypes.create_unicode_buffer(256)
        ctypes.windll.user32.GetClassNameW(hwnd, p, 256)

        if p.value == "WorkerW":
            global desktop_hwnd
            desktop_hwnd = hwnd
            return False  # stop enumeration
        return True

    EnumWindows = ctypes.windll.user32.EnumWindows
    EnumWindows.argtypes = [ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM), wintypes.LPARAM]

    EnumWindows(ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)(enum_windows_proc), 0)

    # Now attach window to desktop layer (WorkerW)
    if desktop_hwnd:
        ctypes.windll.user32.SetParent(hwnd, desktop_hwnd)
