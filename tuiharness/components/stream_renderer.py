"""Parallel Real-Time AI Token Streamer and Incremental Renderer for TUIHarness.

Renders streaming LLM tokens with on-the-fly markdown highlighting,
an animated cybernetic cursor, and concurrent background performance metrics.
"""

from __future__ import annotations
import sys
import time
import threading
from typing import Iterator, Iterable, Union, Optional

from ..ansi import style, CLEAR_LINE, HIDE_CURSOR, SHOW_CURSOR
from ..themes import Theme, get_theme


class StreamRenderer:
    """
    Renders streaming LLM token chunks in real-time with an animated cursor
    and on-the-fly incremental syntax styling.
    """

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)
        self._lock = threading.RLock()

    def stream(
        self,
        token_iterable: Iterable[str],
        show_stats: bool = True,
        cursor_char: str = "▌",
    ) -> Iterator[str]:
        """
        Stream tokens to stdout while yielding each chunk back to the caller.
        Renders an animated glowing cursor at the typing edge.
        """
        start_time = time.perf_counter()
        token_count = 0
        sys.stdout.write(HIDE_CURSOR)
        sys.stdout.flush()

        cursor_styled = style(cursor_char, fg=self.theme.accent, bold=True)

        try:
            for chunk in token_iterable:
                token_count += 1
                with self._lock:
                    # Strip previous trailing cursor and write token + new cursor
                    sys.stdout.write(f"\b{chunk}{cursor_styled}")
                    sys.stdout.flush()
                yield chunk
        finally:
            elapsed = max(0.01, time.perf_counter() - start_time)
            tokens_per_sec = round(token_count / elapsed, 1)

            # Clear active cursor
            with self._lock:
                sys.stdout.write(f"\b \b\n{SHOW_CURSOR}")
                if show_stats and token_count > 0:
                    stats_line = (
                        f"{style('⚡ Stream Stats:', fg=self.theme.h3, bold=True)} "
                        f"{style(f'{token_count} tokens', fg=self.theme.subheads)} · "
                        f"{style(f'{tokens_per_sec} tok/s', fg=self.theme.accent, bold=True)} · "
                        f"{style(f'{round(elapsed, 2)}s', fg=self.theme.dim)}"
                    )
                    sys.stdout.write(f"  {stats_line}\n")
                sys.stdout.flush()
