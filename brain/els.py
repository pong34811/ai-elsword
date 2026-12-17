"""Shared helpers: find the Elsword window, screenshot it, click and press keys.

Coordinates are game-client pixels (1835x1032 when the window is at its
current size). Keyboard uses scripts/tutorial_keys.py (SendInput, wVk+wScan,
real hold time), which is the method verified to work with the game.
"""
import ctypes
import os
import sys
import time
from ctypes import wintypes

from PIL import ImageGrab

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import tutorial_keys as tk  # noqa: E402

u = ctypes.WinDLL("user32", use_last_error=True)
u.SetProcessDPIAware()

MOUSEEVENTF_LEFTDOWN, MOUSEEVENTF_LEFTUP = 0x0002, 0x0004
MOUSEEVENTF_RIGHTDOWN, MOUSEEVENTF_RIGHTUP = 0x0008, 0x0010


def find_window():
    found = []

    def cb(h, _):
        if u.IsWindowVisible(h):
            b = ctypes.create_unicode_buffer(256)
            u.GetWindowTextW(h, b, 256)
            if "x64] elsword" in b.value.lower():
                found.append(h)
        return True

    u.EnumWindows(ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)(cb), 0)
    if not found:
        raise RuntimeError("Elsword window not found")
    return found[0]


HWND = find_window()


def client_box():
    r = wintypes.RECT()
    u.GetClientRect(HWND, ctypes.byref(r))
    p = wintypes.POINT(0, 0)
    u.ClientToScreen(HWND, ctypes.byref(p))
    return p.x, p.y, p.x + r.right, p.y + r.bottom


def focus():
    tk.focus_elsword(HWND)


def shot(path=None):
    img = ImageGrab.grab(bbox=client_box(), all_screens=True)
    if path:
        img.save(path)
    return img


def move(x, y):
    """Hover only (shows item tooltips without picking the item up)."""
    bx, by, _, _ = client_box()
    focus()
    u.SetCursorPos(bx + x, by + y)


def click(x, y, hold=0.08, button="left"):
    move(x, y)
    time.sleep(0.12)
    down, up = ((MOUSEEVENTF_RIGHTDOWN, MOUSEEVENTF_RIGHTUP) if button == "right"
                else (MOUSEEVENTF_LEFTDOWN, MOUSEEVENTF_LEFTUP))
    u.mouse_event(down, 0, 0, 0, 0)
    time.sleep(hold)
    u.mouse_event(up, 0, 0, 0, 0)


def esc_pressed():
    """F12 = emergency stop (checked with GetAsyncKeyState)."""
    return bool(u.GetAsyncKeyState(0x7B) & 0x8000)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "shot":
        shot(sys.argv[2])
        print(client_box())
    elif cmd == "click":
        click(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "key":
        focus()
        tk.hold(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.08)
