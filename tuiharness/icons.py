"""Universal Icon & Glyph Registry for TUIHarness.

Supports rich Unicode glyphs and Nerd Font symbols with automatic
graceful ASCII fallbacks for legacy or restricted terminal environments.
"""

from __future__ import annotations
import os
import sys
from typing import Dict


# Detect if current terminal safely supports full UTF-8 emojis/symbols
def _supports_utf8() -> bool:
    encoding = getattr(sys.stdout, "encoding", "") or ""
    return "utf" in encoding.lower() or os.name != "nt"


class Icons:
    """Universal Glyph Registry for Agent Workflows and TUI components."""

    # Status indicators
    SUCCESS = "✔" if _supports_utf8() else "[OK]"
    CHECK = "✔" if _supports_utf8() else "[OK]"
    RUNNING = "◐" if _supports_utf8() else "[*]"
    PENDING = "○" if _supports_utf8() else "[-]"
    ERROR = "✖" if _supports_utf8() else "[X]"
    CROSS = "✖" if _supports_utf8() else "[X]"
    WARNING = "⚠" if _supports_utf8() else "[!]"
    SKIPPED = "↷" if _supports_utf8() else "[~]"
    INFO = "ℹ" if _supports_utf8() else "[i]"

    # Agent Cognitive Triad roles & AI icons
    ROBOT = "🤖" if _supports_utf8() else "[AI]"
    THINKING = "🧠" if _supports_utf8() else "[THINK]"
    PULSE = "⚡" if _supports_utf8() else "~"
    EXPLORER = "🧭" if _supports_utf8() else "[EXP]"
    IMPLEMENTER = "⚡" if _supports_utf8() else "[IMP]"
    VERIFIER = "🛡️" if _supports_utf8() else "[VER]"
    PLANNER = "🧠" if _supports_utf8() else "[PLN]"

    # Code, Tools & Files
    FILE = "📄" if _supports_utf8() else "[F]"
    PYTHON = "🐍" if _supports_utf8() else "PY"
    DIFF_ADD = "＋" if _supports_utf8() else "+"
    DIFF_DEL = "－" if _supports_utf8() else "-"
    DIFF_MOD = "⇄" if _supports_utf8() else "~"
    TERMINAL = "💻" if _supports_utf8() else ">_"
    LOCK = "🔒" if _supports_utf8() else "[L]"
    UNLOCK = "🔓" if _supports_utf8() else "[U]"
    UNDO = "⎌" if _supports_utf8() else "<-"

    # Telemetry & Metrics
    CPU = "⚡" if _supports_utf8() else "CPU"
    RAM = "▦" if _supports_utf8() else "RAM"
    VRAM = "🎮" if _supports_utf8() else "VRAM"
    CLOCK = "⏱" if _supports_utf8() else "T:"
    COST = "💰" if _supports_utf8() else "$"
    SPARKLE = "✨" if _supports_utf8() else "*"

    # Markdown elements
    BULLET = "•" if _supports_utf8() else "*"
    ARROW_RIGHT = "→" if _supports_utf8() else "->"
    ARROW_DOWN = "↓" if _supports_utf8() else "v"
    DIVIDER = "─" if _supports_utf8() else "-"
    VERTICAL = "│" if _supports_utf8() else "|"
    CORNER_TL = "╭" if _supports_utf8() else "+"
    CORNER_TR = "╮" if _supports_utf8() else "+"
    CORNER_BL = "╰" if _supports_utf8() else "+"
    CORNER_BR = "╯" if _supports_utf8() else "+"
    BRANCH = "├── " if _supports_utf8() else "|-- "
    BRANCH_LAST = "└── " if _supports_utf8() else "`-- "


def get_status_icon(status: str) -> str:
    """Retrieve color-neutral status icon from status string."""
    s = status.lower().strip()
    if s in ("done", "success", "passed", "complete"):
        return Icons.SUCCESS
    if s in ("working", "running", "active", "in_progress"):
        return Icons.RUNNING
    if s in ("failed", "error", "broken"):
        return Icons.ERROR
    if s in ("warning", "warn"):
        return Icons.WARNING
    if s in ("skipped", "ignored"):
        return Icons.SKIPPED
    return Icons.PENDING
