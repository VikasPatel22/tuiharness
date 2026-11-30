"""Cybernetic Panel and Metrics Card Component.

Renders framed cards, callout containers, and LLM telemetry metric summaries
for AI agents.
"""

from __future__ import annotations
from typing import Optional, Union, List, Dict, Any

from ..ansi import style, visible_len
from ..themes import Theme, get_theme
from ..icons import Icons


class Panel:
    """Framed cybernetic container box with header, body, and subtitle."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)

    def render(
        self,
        content: str,
        title: Optional[str] = None,
        subtitle: Optional[str] = None,
        width: int = 70,
        border_color: Optional[str] = None,
    ) -> str:
        """Render content wrapped inside an aesthetic border box."""
        bc = border_color or self.theme.border
        inner_w = width - 4

        # Header
        lines: List[str] = []
        if title:
            vis_title = visible_len(title)
            rem = max(2, width - vis_title - 6)
            top = f"  {style('╭─', fg=bc)} {style(title, fg=self.theme.h2, bold=True)} {style('─' * rem + '╮', fg=bc)}"
        else:
            top = f"  {style('╭' + '─' * (width - 2) + '╮', fg=bc)}"
        lines.append(top)

        # Body
        for raw_line in content.splitlines():
            v_len = visible_len(raw_line)
            pad = max(0, inner_w - v_len)
            lines.append(f"  {style('│', fg=bc)}  {raw_line}{' ' * pad}{style('│', fg=bc)}")

        # Subtitle / Footer
        if subtitle:
            vis_sub = visible_len(subtitle)
            rem = max(2, width - vis_sub - 6)
            bot = f"  {style('╰─', fg=bc)} {style(subtitle, fg=self.theme.dim, italic=True)} {style('─' * rem + '╯', fg=bc)}"
        else:
            bot = f"  {style('╰' + '─' * (width - 2) + '╯', fg=bc)}"
        lines.append(bot)

        return "\n".join(lines)


class MetricsCard:
    """Renders high-density LLM telemetry & agent resource utilization metrics."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)
        self.panel = Panel(self.theme)

    def _row(self, label: str, val_str: str, col_w: int = 20) -> str:
        lbl_styled = style(label, fg=self.theme.subheads, bold=True)
        pad = " " * max(1, col_w - len(label))
        return f"{lbl_styled}{pad}{val_str}"

    def render(
        self,
        model: str,
        latency_s: float,
        prompt_tokens: int,
        completion_tokens: int,
        tps: Optional[float] = None,
        cost_usd: Optional[float] = None,
        cache_hit_rate: Optional[float] = None,
        width: int = 68,
    ) -> str:
        """Render a cybernetic metrics card with LLM usage indicators."""
        total_tokens = prompt_tokens + completion_tokens
        calc_tps = tps or (completion_tokens / max(0.001, latency_s))

        title = f"{Icons.ROBOT} Agent Telemetry [{model}]"

        rows = [
            self._row("Latency:", style(f"{latency_s:.2f}s", fg=self.theme.accent, bold=True)),
            self._row("Throughput:", style(f"{calc_tps:.1f} tokens/sec", fg=self.theme.success, bold=True)),
            self._row("Prompt Tokens:", style(str(prompt_tokens), fg=self.theme.quote)),
            self._row("Completion Tokens:", style(str(completion_tokens), fg=self.theme.quote)),
            self._row("Total Tokens:", style(str(total_tokens), fg=self.theme.h1, bold=True)),
        ]

        if cost_usd is not None:
            rows.append(self._row("Estimated Cost:", style(f"${cost_usd:.5f}", fg=self.theme.warning, bold=True)))

        if cache_hit_rate is not None:
            pct = cache_hit_rate * 100
            rows.append(self._row("Cache Hit Rate:", style(f"{pct:.1f}%", fg=self.theme.accent)))

        content = "\n".join(rows)
        return self.panel.render(
            content,
            title=title,
            subtitle=f"EdgeMind Engine • {Icons.PULSE} Active",
            width=width,
        )
