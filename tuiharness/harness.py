"""Master TUIHarness Controller.

Unified orchestrator uniting shimmer waves, 20+ spinners, KaTeX math,
GitHub Markdown, surgical diff review, reactive step trees, and live streaming.
"""

from __future__ import annotations
import sys
from typing import Optional, Union, Sequence, Iterable, Iterator, List

from .ansi import style, init_terminal, visible_len
from .themes import Theme, get_theme
from .icons import Icons
from .spinners import Spinner, SPINNERS
from .shimmer import Shimmer
from .math_renderer import format_math_block, format_inline_math, render_latex_to_unicode
from .markdown import MarkdownRenderer
from .components.diff_viewer import DiffViewer
from .components.tree import StepTree
from .components.stream_renderer import StreamRenderer
from .components.hud import StatusHUD, AudioHUD


class TUIHarness:
    """
    Central TUI orchestration suite for Autonomous AI Agents and CLI developer tools.
    """

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        init_terminal()
        self.theme = get_theme(theme)
        self.markdown_engine = MarkdownRenderer(theme=self.theme)
        self.diff_engine = DiffViewer(theme=self.theme)
        self.stream_engine = StreamRenderer(theme=self.theme)
        self.status_hud = StatusHUD(theme=self.theme)
        self.audio_hud = AudioHUD(theme=self.theme)

    def spinner(
        self,
        name_or_frames: Union[str, Sequence[str]] = "dots",
        text: str = "",
        show_elapsed: bool = True,
    ) -> Spinner:
        """Create an animated background spinner context manager."""
        return Spinner(
            name_or_frames=name_or_frames,
            text=text,
            theme=self.theme,
            show_elapsed=show_elapsed,
        )

    def shimmer(
        self,
        text: str,
        fps: int = 40,
        show_elapsed: bool = True,
        prefix_icon: str = "⚡",
    ) -> Shimmer:
        """Create a 24-bit TrueColor gradient wave thinking animation."""
        return Shimmer(
            text=text,
            theme=self.theme,
            fps=fps,
            show_elapsed=show_elapsed,
            prefix_icon=prefix_icon,
        )

    def markdown(self, md_text: str) -> str:
        """Render Markdown document string with TrueColor styling and inline math."""
        return self.markdown_engine.render(md_text)

    def print_markdown(self, md_text: str) -> None:
        """Render and print Markdown document directly to stdout."""
        print(self.markdown(md_text))

    def math(self, formula: str, block: bool = True) -> str:
        """Render LaTeX formula to styled Unicode equation."""
        if block:
            return format_math_block(formula, theme=self.theme)
        return format_inline_math(formula, theme=self.theme)

    def print_math(self, formula: str, block: bool = True) -> None:
        """Render and print LaTeX equation directly to stdout."""
        print(self.math(formula, block=block))

    def tree(self, root_title: str) -> StepTree:
        """Initialize a reactive agent thought & execution progress tree."""
        return StepTree(root_title=root_title, theme=self.theme)

    def diff(
        self,
        file_path: str,
        old_text: str,
        new_text: str,
        title: Optional[str] = None,
    ) -> str:
        """Render high-contrast character-highlighted surgical diff box."""
        return self.diff_engine.render_diff(file_path, old_text, new_text, title=title)

    def confirm_diff(
        self,
        file_path: str,
        old_text: str,
        new_text: str,
        prompt_message: str = "Apply this surgical mutation?",
    ) -> bool:
        """Display diff and prompt human operator for interactive approval gate."""
        return self.diff_engine.confirm_diff(file_path, old_text, new_text, prompt_message)

    def stream(
        self,
        token_iterable: Iterable[str],
        show_stats: bool = True,
        cursor_char: str = "▌",
    ) -> Iterator[str]:
        """Pipe and render streaming LLM tokens with real-time glowing cursor."""
        yield from self.stream_engine.stream(
            token_iterable,
            show_stats=show_stats,
            cursor_char=cursor_char,
        )

    def hud(
        self,
        steps: Optional[str] = None,
        cost: Optional[str] = None,
        memory: Optional[str] = None,
        circuit: str = "NORMAL",
        grounded: Optional[str] = None,
    ) -> str:
        """Render cybernetic status dashboard bar."""
        return self.status_hud.render_bar(
            steps=steps,
            cost=cost,
            memory=memory,
            circuit=circuit,
            grounded=grounded,
        )

    def waveform(self, amplitudes: List[float], width: int = 32, title: Optional[str] = None) -> str:
        """Render ASCII audio amplitude waveform oscilloscope."""
        return self.audio_hud.render_waveform(amplitudes, width=width, title=title)

    def box(self, title: str, content: str) -> str:
        """Render text enclosed inside a cybernetic rounded border card."""
        lines = content.splitlines()
        max_w = max(len(title) + 6, *(visible_len(l) for l in lines)) if lines else 40
        top = f"  {style('╭─', fg=self.theme.border)} {style(title, fg=self.theme.subheads, bold=True)} {style('─' * max(0, max_w - len(title) - 4) + '╮', fg=self.theme.border)}"
        bot = f"  {style('╰' + '─' * (max_w + 2) + '╯', fg=self.theme.border)}"

        body = []
        for l in lines:
            pad = " " * (max_w - visible_len(l))
            body.append(f"  {style('│', fg=self.theme.border)}  {l}{pad}  {style('│', fg=self.theme.border)}")

        return "\n".join([top] + body + [bot])

    def banner(self, title: str, subtitle: Optional[str] = None) -> None:
        """Print an eye-catching branded cybernetic TUI banner."""
        w = max(50, len(title) + 10, len(subtitle or "") + 10)
        print(f"\n{style('═' * w, fg=self.theme.accent, bold=True)}")
        print(f"  {style(title, fg=self.theme.subheads, bold=True)}")
        if subtitle:
            print(f"  {style(subtitle, fg=self.theme.dim, italic=True)}")
        print(f"{style('═' * w, fg=self.theme.accent, bold=True)}\n")
