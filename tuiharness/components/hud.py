"""Status HUD and ASCII Waveform Audio Oscilloscope for TUIHarness.

Provides persistent status indicators for agent steps, loop health,
and real-time ASCII audio amplitude visualization.
"""

from __future__ import annotations
from typing import Dict, Any, List, Optional, Union

from ..ansi import style, visible_len
from ..themes import Theme, get_theme
from ..icons import Icons

_WAVE_BARS = (" ", " ", "▂", "▃", "▄", "▅", "▆", "▇", "█")


class StatusHUD:
    """Renders cybernetic status dashboard cards and status bars."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)

    def render_bar(
        self,
        steps: Optional[str] = None,
        cost: Optional[str] = None,
        memory: Optional[str] = None,
        circuit: str = "NORMAL",
        grounded: Optional[str] = None,
    ) -> str:
        """Render a compact horizontal cybernetic status HUD bar."""
        chips: List[str] = []

        if circuit == "NORMAL":
            c_styled = style(f"● CIRCUIT: {circuit}", fg=self.theme.success, bold=True)
        else:
            c_styled = style(f"▲ CIRCUIT: {circuit}", fg=self.theme.warning, bold=True)
        chips.append(c_styled)

        if steps:
            chips.append(f"{style(Icons.CLOCK, fg=self.theme.h3)} Steps: {style(steps, fg=self.theme.subheads)}")
        if cost:
            chips.append(f"{style(Icons.COST, fg=self.theme.bullets)} Cost: {style(cost, fg=self.theme.subheads)}")
        if memory:
            chips.append(f"{style(Icons.RAM, fg=self.theme.info)} Mem: {style(memory, fg=self.theme.subheads)}")
        if grounded:
            chips.append(f"{style('🛡️', fg=self.theme.success)} Grounded: {style(grounded, fg=self.theme.accent, bold=True)}")

        sep = style(" │ ", fg=self.theme.border)
        bar_content = sep.join(chips)
        border_len = visible_len(bar_content) + 4

        top_line = style(f"╭─[{Icons.TERMINAL} AGENT HUD]─{'─' * max(0, border_len - 17)}╮", fg=self.theme.border)
        mid_line = f"{style('│', fg=self.theme.border)}  {bar_content}  {style('│', fg=self.theme.border)}"
        bot_line = style(f"╰{'─' * border_len}╯", fg=self.theme.border)

        return "\n".join([top_line, mid_line, bot_line])


class AudioHUD:
    """Renders live ASCII audio amplitude waveforms for EdgeMind-Voice playback."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)

    def render_waveform(
        self,
        amplitudes: List[float],
        width: int = 32,
        title: Optional[str] = None,
    ) -> str:
        """
        Convert list of normalized audio amplitudes [0.0 to 1.0]
        into an animated ASCII oscilloscope line.
        """
        sampled = amplitudes[-width:] if len(amplitudes) >= width else amplitudes + [0.0] * (width - len(amplitudes))

        chars: List[str] = []
        for amp in sampled:
            clamped = max(0.0, min(1.0, amp))
            idx = int(clamped * (len(_WAVE_BARS) - 1))
            bar_char = _WAVE_BARS[idx]
            chars.append(style(bar_char, fg=self.theme.accent, bold=True))

        wave_str = "".join(chars)
        t_str = f" {title} " if title else " Audio Stream "
        return f"{style('♫ [', fg=self.theme.dim)}{wave_str}{style(f']{t_str}', fg=self.theme.dim)}"
