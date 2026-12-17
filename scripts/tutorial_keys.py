"""Reusable keyboard input helper for Elsword tutorial via SendInput."""

import ctypes
from ctypes import wintypes
import sys
import time

user32 = ctypes.WinDLL("user32", use_last_error=True)

INPUT_KEYBOARD = 1
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002

# (vk, scan, is_extended)
KEYS = {
    "left": (0x25, 0x4B, True),
    "up": (0x26, 0x48, True),
    "right": (0x27, 0x4D, True),
    "down": (0x28, 0x50, True),
    "return": (0x0D, 0x1C, False),
    "space": (0x20, 0x39, False),
    "z": (0x5A, 0x2C, False),
    "x": (0x58, 0x2D, False),
    "a": (0x41, 0x1E, False),
    "s": (0x53, 0x1F, False),
    "d": (0x44, 0x20, False),
    "c": (0x43, 0x2E, False),
    "ctrl": (0x11, 0x1D, False),
    "escape": (0x1B, 0x01, False),
        "lbrack": (0xBB, 0x1A, False),
        "u": (0x55, 0x17, False),
            "i": (0x49, 0x1C, False),
                "o": (0x4F, 0x18, False),
                    "alt": (0x12, 0x38, False),
                    "f4": (0x73, 0x3F, False),
                        "l": (0x4C, 0x15, False),
                            "shift": (0x10, 0x2A, False),
                            "1": (0x31, 0x02, False),
    "2": (0x32, 0x03, False),
    "3": (0x33, 0x04, False),
    "4": (0x34, 0x05, False),
}


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_size_t),
    ]


class INPUT(ctypes.Structure):
    class _I(ctypes.Union):
        _fields_ = [("ki", KEYBDINPUT), ("padding", ctypes.c_ubyte * 32)]

    _fields_ = [("type", wintypes.DWORD), ("_i", _I)]


def focus_elsword(hwnd: int = 57806870) -> None:
    user32.ShowWindow(hwnd, 9)
    user32.SetForegroundWindow(hwnd)
    time.sleep(0.1)


def send_key(name: str, up: bool = False) -> None:
    vk, scan, ext = KEYS[name.lower()]
    flags = (KEYEVENTF_EXTENDEDKEY if ext else 0) | (KEYEVENTF_KEYUP if up else 0)
    inp = INPUT(type=INPUT_KEYBOARD)
    inp._i.ki = KEYBDINPUT(vk, scan, flags, 0, 0)
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(inp))


def hold(name: str, duration: float) -> None:
    send_key(name, False)
    time.sleep(duration)
    send_key(name, True)


def dash(direction: str, duration: float) -> None:
    hold(direction, 0.06)
    time.sleep(0.06)
    hold(direction, duration)


def jump_move(direction: str, duration: float = 0.7) -> None:
    send_key(direction, False)
    time.sleep(0.05)
    hold("up", 0.25)
    time.sleep(max(0.0, duration - 0.30))
    send_key(direction, True)


def combo(seq: str, gap: float = 0.20) -> None:
    for ch in seq.split(","):
        ch = ch.strip()
        if ch:
            hold(ch, 0.07)
            time.sleep(gap)


if __name__ == "__main__":
    action = sys.argv[1]
    focus_elsword()
    if action == "hold":
        hold(sys.argv[2], float(sys.argv[3]))
    elif action == "dash":
        dash(sys.argv[2], float(sys.argv[3]))
    elif action == "jump_move":
        jump_move(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.7)
    elif action == "combo":
        combo(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.20)
