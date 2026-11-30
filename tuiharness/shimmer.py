"""Animated Shimmer Wave and Cybernetic Glow engine for TUIHarness.

Renders 24-bit TrueColor gradient sweeps across text at 30-60 FPS
without terminal screen tearing or jitter.
"""

from __future__ import annotations
import sys
import time
import math
import threading
from typing import List, Optional, Union, Sequence

from .ansi import style, fg_color, lerp_color, hex_to_rgb, CLEAR_LINE, HIDE_CURSOR, SHOW_CURSOR
from .themes import Theme, get_theme


class Shimmer:
    """
    Animated gradient shimmer wave running in a daemon thread.
    Animates TrueColor luminosity passing continuously over text.
    """

    def __init__(
        self,
        text: str,
        theme: Union[str, Theme] = "cyberpunk",
        gradient: Optional[Sequence[str]] = None,
        fps: int = 40,
        show_elapsed: bool = True,
        prefix_icon: str = "⚡",
    ):
        self.text = text
        self.theme = get_theme(theme)
        self.gradient = list(gradient) if gradient else list(self.theme.shimmer_gradient)
        self.fps = max(10, min(60, fps))
        self.delay = 1.0 / self.fps
        self.show_elapsed = show_elapsed
        self.prefix_icon = prefix_icon
        self._stop_event = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._start_time = 0.0

    def update_text(self, text: str) -> None:
        """Update message text during shimmer animation."""
        self.text = text

    def start(self) -> Shimmer:
        """Start the background shimmer animation loop."""
        self._start_time = time.perf_counter()
        self._stop_event.clear()
        sys.stdout.write(HIDE_CURSOR)
        sys.stdout.flush()

        self._thread = threading.Thread(target=self._shimmer_loop, daemon=True)
        self._thread.start()
        return self

    def stop(self, final_message: Optional[str] = None) -> None:
        """Halt animation, restore terminal cursor, and write final line."""
        self._stop_event.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=0.3)

        sys.stdout.write(CLEAR_LINE + SHOW_CURSOR)
        if final_message:
            elapsed = round(time.perf_counter() - self._start_time, 2)
            sys.stdout.write(f"{final_message} {style(f'({elapsed}s)', fg=self.theme.dim)}\n")
        sys.stdout.flush()

    def _shimmer_loop(self) -> None:
        offset = 0.0
        wave_width = 10.0
        n_grad = len(self.gradient)

        while not self._stop_event.is_set():
            chars = list(self.text)
            n_chars = len(chars)
            rendered_chars = []

            for i, ch in enumerate(chars):
                if ch.isspace():
                    rendered_chars.append(ch)
                    continue

                # Compute distance along the cyclical wave
                phase = (i - offset) % wave_width
                t = (math.sin(phase / wave_width * 2 * math.pi) + 1.0) / 2.0

                idx1 = int(t * (n_grad - 1))
                idx2 = min(n_grad - 1, idx1 + 1)
                sub_t = (t * (n_grad - 1)) - idx1

                col = lerp_color(self.gradient[idx1], self.gradient[idx2], sub_t)
                rendered_chars.append(f"{fg_color(col)}{ch}")

            colored_text = "".join(rendered_chars) + "\033[0m"
            icon_str = style(self.prefix_icon, fg=self.theme.accent, bold=True)

            elapsed_str = ""
            if self.show_elapsed:
                elapsed = round(time.perf_counter() - self._start_time, 1)
                elapsed_str = f" {style(f'{elapsed}s', fg=self.theme.dim)}"

            line = f"{CLEAR_LINE}{icon_str} {colored_text}{elapsed_str}"
            sys.stdout.write(line)
            sys.stdout.flush()

            offset += 0.4
            time.sleep(self.delay)

    def __enter__(self) -> Shimmer:
        return self.start()

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.stop()
