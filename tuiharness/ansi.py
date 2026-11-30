"""ANSI TrueColor styling and terminal cursor primitives for TUIHarness.

Cross-platform 24-bit TrueColor rendering, cursor positioning,
and Windows Virtual Terminal Sequences (VTS) initialization.
"""

from __future__ import annotations
import os
import sys
import re
import ctypes
from typing import Tuple, Union, Optional

_ANSI_REGEX = re.compile(r"\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")

# Terminal capability detection
_TRUECOLOR_CHECKED = False
_TRUECOLOR_SUPPORTED = False


def init_terminal() -> bool:
    """Initialize terminal for ANSI escape codes and 24-bit TrueColor.

    On Windows 10/11, enables ENABLE_VIRTUAL_TERMINAL_PROCESSING.
    """
    global _TRUECOLOR_CHECKED, _TRUECOLOR_SUPPORTED
    if _TRUECOLOR_CHECKED:
        return _TRUECOLOR_SUPPORTED

    _TRUECOLOR_SUPPORTED = True
    if os.name == "nt":
        try:
            kernel32 = ctypes.windll.kernel32
            # STD_OUTPUT_HANDLE = -11
            handle = kernel32.GetStdHandle(-11)
            mode = ctypes.c_ulong()
            if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                # ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
                kernel32.SetConsoleMode(handle, mode.value | 0x0004)
        except Exception:
            pass

    # Check color environment flags
    colorterm = os.environ.get("COLORTERM", "").lower()
    term = os.environ.get("TERM", "").lower()
    if colorterm in ("truecolor", "24bit") or "256color" in term or os.name == "nt":
        _TRUECOLOR_SUPPORTED = True

    _TRUECOLOR_CHECKED = True
    return _TRUECOLOR_SUPPORTED


def hex_to_rgb(hex_code: str) -> Tuple[int, int, int]:
    """Parse #RRGGBB or #RGB hex string into (r, g, b) tuple."""
    clean = hex_code.lstrip("#")
    if len(clean) == 3:
        clean = "".join(c * 2 for c in clean)
    if len(clean) != 6:
        return (255, 255, 255)
    try:
        r = int(clean[0:2], 16)
        g = int(clean[2:4], 16)
        b = int(clean[4:6], 16)
        return (r, g, b)
    except ValueError:
        return (255, 255, 255)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Format RGB integers to a #RRGGBB string."""
    return f"#{r:02x}{g:02x}{b:02x}"


def lerp_color(
    c1: Union[str, Tuple[int, int, int]],
    c2: Union[str, Tuple[int, int, int]],
    factor: float,
) -> Tuple[int, int, int]:
    """Linear interpolation between two colors by factor [0.0, 1.0]."""
    r1, g1, b1 = hex_to_rgb(c1) if isinstance(c1, str) else c1
    r2, g2, b2 = hex_to_rgb(c2) if isinstance(c2, str) else c2
    t = max(0.0, min(1.0, factor))
    r = int(r1 + (r2 - r1) * t)
    g = int(g1 + (g2 - g1) * t)
    b = int(b1 + (b2 - b1) * t)
    return (r, g, b)


def fg_color(color: Union[str, Tuple[int, int, int]]) -> str:
    """Generate 24-bit TrueColor foreground ANSI escape sequence."""
    r, g, b = hex_to_rgb(color) if isinstance(color, str) else color
    return f"\033[38;2;{r};{g};{b}m"


def bg_color(color: Union[str, Tuple[int, int, int]]) -> str:
    """Generate 24-bit TrueColor background ANSI escape sequence."""
    r, g, b = hex_to_rgb(color) if isinstance(color, str) else color
    return f"\033[48;2;{r};{g};{b}m"


RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"
UNDERLINE = "\033[4m"
BLINK = "\033[5m"
INVERT = "\033[7m"
STRIKE = "\033[9m"

# Cursor escape sequence constants
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CLEAR_LINE = "\033[2K\r"
CLEAR_SCREEN = "\033[2J\033[H"
CURSOR_UP = lambda n=1: f"\033[{n}A"
CURSOR_DOWN = lambda n=1: f"\033[{n}B"
CURSOR_FORWARD = lambda n=1: f"\033[{n}C"
CURSOR_BACK = lambda n=1: f"\033[{n}D"
CURSOR_TO_COL = lambda col=1: f"\033[{col}G"
CURSOR_POS = lambda row=1, col=1: f"\033[{row};{col}H"


def cursor_up(n: int = 1) -> None:
    """Move cursor up n lines and flush output."""
    sys.stdout.write(f"\033[{n}A")
    sys.stdout.flush()


def cursor_down(n: int = 1) -> None:
    """Move cursor down n lines and flush output."""
    sys.stdout.write(f"\033[{n}B")
    sys.stdout.flush()


def clear_line() -> None:
    """Clear current terminal line and carriage return."""
    sys.stdout.write(CLEAR_LINE)
    sys.stdout.flush()


def hide_cursor() -> None:
    """Hide terminal cursor."""
    sys.stdout.write(HIDE_CURSOR)
    sys.stdout.flush()


def show_cursor() -> None:
    """Show terminal cursor."""
    sys.stdout.write(SHOW_CURSOR)
    sys.stdout.flush()


def style(
    text: str,
    fg: Optional[Union[str, Tuple[int, int, int]]] = None,
    bg: Optional[Union[str, Tuple[int, int, int]]] = None,
    bold: bool = False,
    dim: bool = False,
    italic: bool = False,
    underline: bool = False,
    strike: bool = False,
) -> str:
    """Apply TrueColor styling and text attributes to a string."""
    init_terminal()
    parts = []
    if bold:
        parts.append(BOLD)
    if dim:
        parts.append(DIM)
    if italic:
        parts.append(ITALIC)
    if underline:
        parts.append(UNDERLINE)
    if strike:
        parts.append(STRIKE)
    if fg is not None:
        parts.append(fg_color(fg))
    if bg is not None:
        parts.append(bg_color(bg))

    if not parts:
        return text
    return f"{''.join(parts)}{text}{RESET}"


def strip_ansi(text: str) -> str:
    """Remove all ANSI escape codes to compute visible character length."""
    return _ANSI_REGEX.sub("", text)


def visible_len(text: str) -> int:
    """Return the printable width of a string excluding ANSI codes."""
    return len(strip_ansi(text))
