import ctypes
import ctypes.wintypes as wintypes


def get_workerw():
    """
    Finds the WorkerW window where desktop icons are hosted.
    This method is used by Rainmeter and multiple advanced Windows widgets.
    """

    progman = ctypes.windll.user32.FindWindowW("Progman", None)
    result = ctypes.c_ulong()

    ctypes.windll.user32.SendMessageTimeoutW(
        progman,
        0x052C,  # magic message
        0,
        0,
        0,
        2000,
        ctypes.byref(result)
    )

    workerw = []

    @ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
    def enum_windows_proc(hwnd, lParam):
        p = ctypes.create_unicode_buffer(255)
        ctypes.windll.user32.GetClassNameW(hwnd, p, 255)

        # We need the WorkerW that has SHELLDLL_DefView as a child
        if p.value == "WorkerW":
            child = ctypes.windll.user32.FindWindowExW(hwnd, None, "SHELLDLL_DefView", None)
            if child:
                workerw.append(hwnd)
                return False
        return True

    ctypes.windll.user32.EnumWindows(enum_windows_proc, 0)

    if workerw:
        return workerw[0]
    else:
        return None


def attach_to_desktop(widget):
    hwnd = int(widget.winId())
    workerw = get_workerw()

    if workerw:
        ctypes.windll.user32.SetParent(hwnd, workerw)
        print("✔ Widget attached to Desktop Layer.")
    else:
        print("❌ Could not find WorkerW — fallback failed.")
