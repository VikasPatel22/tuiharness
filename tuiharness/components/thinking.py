"""Agent Thinking & Chain-of-Thought (CoT) Display Component.

Provides cybernetic collapsible thinking boxes, reasoning traces,
and token/duration metrics for autonomous AI agents.
"""

from __future__ import annotations
import time
from typing import Optional, Union, List

from ..ansi import style, visible_len
from ..themes import Theme, get_theme
from ..icons import Icons


class ThinkingBox:
    """Renders structured AI reasoning and Chain-of-Thought (CoT) blocks."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)

    def render(
        self,
        thought_text: str,
        title: str = "Reasoning & Chain of Thought",
        duration_s: Optional[float] = None,
        token_count: Optional[int] = None,
        collapsed: bool = False,
        width: int = 80,
    ) -> str:
        """Render a cybernetic thought block.

        If collapsed is True, only shows a 1-line summary badge with token & duration stats.
        """
        badge_parts = []
        if duration_s is not None:
            badge_parts.append(f"{duration_s:.2f}s")
        if token_count is not None:
            badge_parts.append(f"{token_count} tokens")

        meta = f" [{', '.join(badge_parts)}]" if badge_parts else ""

        if collapsed:
            chevron = Icons.ARROW_RIGHT
            hdr = f"  {style(chevron, fg=self.theme.accent)} {style(title, fg=self.theme.accent, bold=True)}{style(meta, fg=self.theme.dim)} {style('(collapsed)', fg=self.theme.dim, italic=True)}"
            return hdr

        chevron = Icons.ARROW_DOWN
        top_title = f"{Icons.THINKING} {title}{meta}"
        border_len = max(5, width - visible_len(top_title) - 6)
        top_border = f"  {style('╭─', fg=self.theme.dim)} {style(top_title, fg=self.theme.accent, bold=True)} {style('─' * border_len, fg=self.theme.dim)}"

        lines: List[str] = [top_border]

        # Render content with dimmed / italic thought trace
        for line in thought_text.strip().splitlines():
            lines.append(f"  {style('│', fg=self.theme.dim)}  {style(line, fg=self.theme.quote, italic=True)}")

        bottom_border = f"  {style('╰' + '─' * (width - 2), fg=self.theme.dim)}"
        lines.append(bottom_border)

        return "\n".join(lines)


class ThinkingContext:
    """Context manager to measure and format agent thinking duration in real-time."""

    def __init__(
        self,
        title: str = "Agent Reasoning",
        theme: Union[str, Theme] = "cyberpunk",
        box_renderer: Optional[ThinkingBox] = None,
    ):
        self.title = title
        self.theme = get_theme(theme)
        self.box = box_renderer or ThinkingBox(self.theme)
        self.start_time = 0.0
        self.duration = 0.0

    def __enter__(self) -> ThinkingContext:
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.duration = time.perf_counter() - self.start_time

    def format(self, thought_text: str, token_count: Optional[int] = None) -> str:
        """Format the captured thinking text with exact measured duration."""
        return self.box.render(
            thought_text,
            title=self.title,
            duration_s=self.duration,
            token_count=token_count,
        )
