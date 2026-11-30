"""Complete 20+ Spinner Catalog and Animated Controller for TUIHarness.

Provides thread-safe non-blocking terminal animation at configurable FPS.
"""

from __future__ import annotations
import sys
import time
import threading
from dataclasses import dataclass
from typing import Tuple, Dict, Optional, Union, Sequence

from .ansi import style, CLEAR_LINE, HIDE_CURSOR, SHOW_CURSOR
from .themes import Theme, get_theme


@dataclass
class SpinnerDef:
    """Definition of a spinner animation frame sequence."""
    frames: Tuple[str, ...]
    interval_ms: int = 80
    description: str = ""


SPINNERS: Dict[str, SpinnerDef] = {
    "dots": SpinnerDef(
        frames=("⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"),
        interval_ms=80,
        description="Standard universal Braille dots",
    ),
    "dots_ring": SpinnerDef(
        frames=("⣾", "⣽", "⣻", "⢿", "⡿", "⣟", "⣯", "⣷"),
        interval_ms=80,
        description="Outer-ring Braille rotation",
    ),
    "arc": SpinnerDef(
        frames=("◜", "◠", "◝", "◞", "◡", "◟"),
        interval_ms=90,
        description="Smooth rotating arc",
    ),
    "pulse": SpinnerDef(
        frames=("●", "◐", "○", "◑"),
        interval_ms=120,
        description="Circular lunar pulse",
    ),
    "quantum": SpinnerDef(
        frames=("▏", "▎", "▍", "▌", "▋", "▊", "▉", "█", "▉", "▊", "▋", "▌", "▍", "▎"),
        interval_ms=65,
        description="Sliding quantum block scanner",
    ),
    "blocks": SpinnerDef(
        frames=("▖", "▘", "▝", "▗"),
        interval_ms=100,
        description="Retro pixel blocks",
    ),
    "equalizer": SpinnerDef(
        frames=(" ", "▃", "▄", "▅", "▆", "▇", "█", "▇", "▆", "▅", "▄", "▃"),
        interval_ms=75,
        description="Audio equalizer meter",
    ),
    "cyber_hex": SpinnerDef(
        frames=("⬡", "⬢", "⬡", "⬢"),
        interval_ms=140,
        description="Cyberpunk glowing hexagon",
    ),
    "sparkle": SpinnerDef(
        frames=("·", "✢", "✦", "★", "✦", "✢"),
        interval_ms=100,
        description="Astral star sparkle",
    ),
    "orbital": SpinnerDef(
        frames=("🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘"),
        interval_ms=120,
        description="Lunar orbital rotation",
    ),
    "arrows": SpinnerDef(
        frames=("←", "↖", "↑", "↗", "→", "↘", "↓", "↙"),
        interval_ms=90,
        description="Rotating cardinal compass arrows",
    ),
    "matrix_binary": SpinnerDef(
        frames=("0100", "1010", "0110", "1101", "0011", "1110"),
        interval_ms=90,
        description="Cybernetic matrix stream",
    ),
    "bouncing_bar": SpinnerDef(
        frames=(
            "[    ]", "[=   ]", "[==  ]", "[=== ]", "[====]",
            "[ ===]", "[  ==]", "[   =]", "[    ]",
        ),
        interval_ms=80,
        description="Cylon bouncing bar",
    ),
    "pipe": SpinnerDef(
        frames=("┤", "┘", "┴", "└", "├", "┌", "┬", "┐"),
        interval_ms=85,
        description="Retro box pipe rotation",
    ),
    "clock": SpinnerDef(
        frames=("🕛", "🕐", "🕑", "🕒", "🕓", "🕔", "🕕", "🕖", "🕗", "🕘", "🕙", "🕚"),
        interval_ms=100,
        description="Analog clock face",
    ),
    "hourglass": SpinnerDef(
        frames=("⏳", "⌛"),
        interval_ms=400,
        description="Sand hourglass flip",
    ),
    "radar": SpinnerDef(
        frames=("▰▱▱", "▰▰▱", "▰▰▰", "▱▰▰", "▱▱▰", "▱▱▱"),
        interval_ms=110,
        description="Horizontal radar ping sweep",
    ),
    "ascii_line": SpinnerDef(
        frames=("-", "\\", "|", "/"),
        interval_ms=90,
        description="1980s UNIX terminal slash",
    ),
    "ascii_bounce": SpinnerDef(
        frames=("( ●    )", "(  ●   )", "(   ●  )", "(    ● )", "(   ●  )", "(  ●   )"),
        interval_ms=90,
        description="ASCII bouncing ball",
    ),
    "ascii_clean": SpinnerDef(
        frames=("[ - ]", "[ \\ ]", "[ | ]", "[ / ]"),
        interval_ms=90,
        description="Strict pure ASCII brackets",
    ),
}


class Spinner:
    """
    Animated terminal spinner running in a background thread.
    Can be used as a context manager or manually controlled.
    """

    def __init__(
        self,
        name_or_frames: Union[str, Sequence[str]] = "dots",
        text: str = "",
        theme: Union[str, Theme] = "cyberpunk",
        show_elapsed: bool = True,
    ):
        self.text = text
        self.theme = get_theme(theme)
        self.show_elapsed = show_elapsed
        self._stop_event = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._start_time = 0.0

        if isinstance(name_or_frames, str):
            sdef = SPINNERS.get(name_or_frames.lower(), SPINNERS["dots"])
            self.frames = sdef.frames
            self.interval = sdef.interval_ms / 1000.0
        else:
            self.frames = tuple(name_or_frames)
            self.interval = 0.08

    def update_text(self, text: str) -> None:
        """Dynamically update message text while spinner is running."""
        self.text = text

    def start(self) -> Spinner:
        """Start the background spinner thread."""
        self._start_time = time.perf_counter()
        self._stop_event.clear()
        sys.stdout.write(HIDE_CURSOR)
        sys.stdout.flush()

        self._thread = threading.Thread(target=self._spin_loop, daemon=True)
        self._thread.start()
        return self

    def stop(self, success_message: Optional[str] = None) -> None:
        """Stop the spinner, restore cursor, and optionally write a final status line."""
        self._stop_event.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=0.3)

        sys.stdout.write(CLEAR_LINE + SHOW_CURSOR)
        if success_message:
            elapsed = round(time.perf_counter() - self._start_time, 2)
            sys.stdout.write(f"{success_message} {style(f'({elapsed}s)', fg=self.theme.dim)}\n")
        sys.stdout.flush()

    def _spin_loop(self) -> None:
        idx = 0
        n_frames = len(self.frames)
        while not self._stop_event.is_set():
            frame = self.frames[idx % n_frames]
            colored_frame = style(frame, fg=self.theme.accent, bold=True)
            elapsed_str = ""
            if self.show_elapsed:
                elapsed = round(time.perf_counter() - self._start_time, 1)
                elapsed_str = f" {style(f'{elapsed}s', fg=self.theme.dim)}"

            line = f"{CLEAR_LINE}{colored_frame} {self.text}{elapsed_str}"
            sys.stdout.write(line)
            sys.stdout.flush()

            idx += 1
            time.sleep(self.interval)

    def __enter__(self) -> Spinner:
        return self.start()

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        if exc_type is not None:
            self.stop()
        else:
            self.stop()
