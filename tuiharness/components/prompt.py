"""Interactive Agent Prompts and Keyboard Selection Component.

Provides zero-dependency keyboard arrow navigation, confirmation gates,
and multiselect checklists for human-in-the-loop autonomous AI agents.
Works on Windows (msvcrt), Linux/macOS (termios), and falls back gracefully
in non-interactive/CI environments.
"""

from __future__ import annotations
import sys
import os
from typing import List, Optional, Union, Sequence

from ..ansi import style, cursor_up, clear_line, hide_cursor, show_cursor
from ..themes import Theme, get_theme
from ..icons import Icons


def _read_key() -> str:
    """Read a single raw keypress portably across Windows and Unix."""
    if os.name == "nt":
        import msvcrt
        ch = msvcrt.getwch()
        if ch in ("\x00", "\xe0"):  # Special prefix (arrows, function keys)
            ch2 = msvcrt.getwch()
            if ch2 == "H":
                return "UP"
            elif ch2 == "P":
                return "DOWN"
            elif ch2 == "K":
                return "LEFT"
            elif ch2 == "M":
                return "RIGHT"
        elif ch in ("\r", "\n"):
            return "ENTER"
        elif ch == " ":
            return "SPACE"
        elif ch == "\x03":
            raise KeyboardInterrupt
        return ch
    else:
        import termios
        import tty
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
            if ch == "\x1b":
                ch2 = sys.stdin.read(1)
                if ch2 == "[":
                    ch3 = sys.stdin.read(1)
                    if ch3 == "A":
                        return "UP"
                    elif ch3 == "B":
                        return "DOWN"
                    elif ch3 == "C":
                        return "RIGHT"
                    elif ch3 == "D":
                        return "LEFT"
            elif ch in ("\r", "\n"):
                return "ENTER"
            elif ch == " ":
                return "SPACE"
            elif ch == "\x03":
                raise KeyboardInterrupt
            return ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


class Prompt:
    """Interactive human-in-the-loop prompt engine."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)

    def confirm(self, message: str, default: bool = True) -> bool:
        """Prompt user with a styled [Y/n] or [y/N] confirmation."""
        yn_str = f"[{style('Y', bold=True)}/n]" if default else f"[y/{style('N', bold=True)}]"
        prompt_line = f"  {style('?', fg=self.theme.warning, bold=True)} {style(message, fg=self.theme.subheads)} {yn_str}: "

        try:
            val = input(prompt_line).strip().lower()
            if not val:
                return default
            return val in ("y", "yes", "true", "1")
        except (EOFError, KeyboardInterrupt):
            print()
            return default

    def text_input(self, message: str, default: str = "") -> str:
        """Prompt user for text input with cybernetic chevron."""
        default_hint = f" ({default})" if default else ""
        prompt_line = f"  {style('❯', fg=self.theme.accent, bold=True)} {style(message, fg=self.theme.subheads)}{default_hint}: "
        try:
            val = input(prompt_line).strip()
            return val if val else default
        except (EOFError, KeyboardInterrupt):
            print()
            return default

    def select(
        self,
        message: str,
        options: Sequence[str],
        default_index: int = 0,
    ) -> int:
        """Interactive arrow-key menu selector. Returns chosen option index."""
        if not options:
            return -1

        # Check if stdin is an interactive TTY
        if not sys.stdin.isatty():
            return default_index

        index = max(0, min(default_index, len(options) - 1))
        num_options = len(options)

        print(f"  {style('?', fg=self.theme.accent, bold=True)} {style(message, fg=self.theme.subheads, bold=True)} {style('(Use ↑/↓ arrows, Enter to select)', fg=self.theme.dim)}")

        hide_cursor()
        try:
            # Print initial options
            for i, opt in enumerate(options):
                if i == index:
                    print(f"    {style('❯', fg=self.theme.accent, bold=True)} {style(opt, fg=self.theme.h1, bold=True)}")
                else:
                    print(f"      {style(opt, fg=self.theme.quote)}")

            while True:
                key = _read_key()
                if key == "UP":
                    index = (index - 1) % num_options
                elif key == "DOWN":
                    index = (index + 1) % num_options
                elif key == "ENTER":
                    break

                # Redraw lines
                cursor_up(num_options)
                for i, opt in enumerate(options):
                    clear_line()
                    if i == index:
                        print(f"    {style('❯', fg=self.theme.accent, bold=True)} {style(opt, fg=self.theme.h1, bold=True)}")
                    else:
                        print(f"      {style(opt, fg=self.theme.quote)}")
        finally:
            show_cursor()

        return index

    def multiselect(
        self,
        message: str,
        options: Sequence[str],
        defaults: Optional[Sequence[int]] = None,
    ) -> List[int]:
        """Interactive multiselect checklist. Space to toggle, Enter to confirm."""
        if not options:
            return []

        if not sys.stdin.isatty():
            return list(defaults or [])

        selected = set(defaults or [])
        index = 0
        num_options = len(options)

        print(f"  {style('?', fg=self.theme.accent, bold=True)} {style(message, fg=self.theme.subheads, bold=True)} {style('(Space to toggle, Enter to confirm)', fg=self.theme.dim)}")

        hide_cursor()
        try:
            for i, opt in enumerate(options):
                mark = f"[{style('✔', fg=self.theme.success, bold=True)}]" if i in selected else f"[{style(' ', fg=self.theme.dim)}]"
                cursor = style("❯", fg=self.theme.accent, bold=True) if i == index else " "
                print(f"    {cursor} {mark} {style(opt, fg=self.theme.quote)}")

            while True:
                key = _read_key()
                if key == "UP":
                    index = (index - 1) % num_options
                elif key == "DOWN":
                    index = (index + 1) % num_options
                elif key == "SPACE":
                    if index in selected:
                        selected.remove(index)
                    else:
                        selected.add(index)
                elif key == "ENTER":
                    break

                cursor_up(num_options)
                for i, opt in enumerate(options):
                    clear_line()
                    mark = f"[{style('✔', fg=self.theme.success, bold=True)}]" if i in selected else f"[{style(' ', fg=self.theme.dim)}]"
                    cursor = style("❯", fg=self.theme.accent, bold=True) if i == index else " "
                    txt_style = style(opt, fg=self.theme.h1, bold=True) if i == index else style(opt, fg=self.theme.quote)
                    print(f"    {cursor} {mark} {txt_style}")
        finally:
            show_cursor()

        return sorted(list(selected))
