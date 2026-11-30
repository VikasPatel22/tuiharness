"""Master TUIHarness Controller.

Unified orchestrator uniting shimmer waves, 20+ spinners, KaTeX math,
GitHub Markdown, surgical git diff review, reactive step trees, live streaming,
thinking blocks, tables, panels, and interactive prompts.
"""

from __future__ import annotations
import sys
from typing import Optional, Union, Sequence, Iterable, Iterator, List, Any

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
from .components.thinking import ThinkingBox, ThinkingContext
from .components.table import Table
from .components.panel import Panel, MetricsCard
from .components.prompt import Prompt


class TUIHarness:
    """Central TUI orchestration suite for Autonomous AI Agents and CLI developer tools."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        init_terminal()
        self.theme = get_theme(theme)
        self.markdown_engine = MarkdownRenderer(theme=self.theme)
        self.diff_engine = DiffViewer(theme=self.theme)
        self.stream_engine = StreamRenderer(theme=self.theme)
        self.status_hud = StatusHUD(theme=self.theme)
        self.audio_hud = AudioHUD(theme=self.theme)
        self.thinking_box = ThinkingBox(theme=self.theme)
        self.panel_engine = Panel(theme=self.theme)
        self.metrics_card = MetricsCard(theme=self.theme)
        self.prompt_engine = Prompt(theme=self.theme)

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
        side_by_side: bool = False,
        width: int = 100,
    ) -> str:
        """Render high-contrast character/word-highlighted surgical diff box."""
        if side_by_side:
            return self.diff_engine.render_side_by_side(file_path, old_text, new_text, width=width)
        return self.diff_engine.render_diff(file_path, old_text, new_text, title=title)

    def git_diff(
        self,
        repo_dir: str = ".",
        staged: bool = False,
        side_by_side: bool = False,
    ) -> str:
        """Fetch and render live git diff from local repository."""
        return self.diff_engine.render_git_repo_diff(
            repo_dir=repo_dir,
            staged=staged,
            side_by_side=side_by_side,
        )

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

    def thinking(
        self,
        thought_text: str,
        title: str = "Reasoning & Chain of Thought",
        duration_s: Optional[float] = None,
        token_count: Optional[int] = None,
        collapsed: bool = False,
    ) -> str:
        """Render agent reasoning and Chain-of-Thought (CoT) box."""
        return self.thinking_box.render(
            thought_text,
            title=title,
            duration_s=duration_s,
            token_count=token_count,
            collapsed=collapsed,
        )

    def thinking_context(self, title: str = "Agent Reasoning") -> ThinkingContext:
        """Context manager to measure and display agent thinking duration."""
        return ThinkingContext(title=title, theme=self.theme, box_renderer=self.thinking_box)

    def table(
        self,
        headers: Optional[List[str]] = None,
        border_style: str = "rounded",
        zebra: bool = False,
    ) -> Table:
        """Create a new rich terminal Table instance."""
        return Table(
            headers=headers,
            border_style=border_style,
            theme=self.theme,
            zebra=zebra,
        )

    def panel(
        self,
        content: str,
        title: Optional[str] = None,
        subtitle: Optional[str] = None,
        width: int = 70,
    ) -> str:
        """Render text enclosed inside a cybernetic rounded border card."""
        return self.panel_engine.render(
            content,
            title=title,
            subtitle=subtitle,
            width=width,
        )

    def metrics(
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
        """Render high-density LLM telemetry card."""
        return self.metrics_card.render(
            model=model,
            latency_s=latency_s,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            tps=tps,
            cost_usd=cost_usd,
            cache_hit_rate=cache_hit_rate,
            width=width,
        )

    def confirm(self, message: str, default: bool = True) -> bool:
        """Prompt user with interactive styled [Y/n] confirmation."""
        return self.prompt_engine.confirm(message, default=default)

    def select(self, message: str, options: Sequence[str], default_index: int = 0) -> int:
        """Interactive arrow-key menu selector."""
        return self.prompt_engine.select(message, options, default_index=default_index)

    def multiselect(
        self,
        message: str,
        options: Sequence[str],
        defaults: Optional[Sequence[int]] = None,
    ) -> List[int]:
        """Interactive multiselect checklist."""
        return self.prompt_engine.multiselect(message, options, defaults=defaults)

    def input(self, message: str, default: str = "") -> str:
        """Styled text input prompt."""
        return self.prompt_engine.text_input(message, default=default)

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

    def banner(self, title: str, subtitle: Optional[str] = None) -> None:
        """Print an eye-catching branded cybernetic TUI banner."""
        w = max(50, len(title) + 10, len(subtitle or "") + 10)
        print(f"\n{style('═' * w, fg=self.theme.accent, bold=True)}")
        print(f"  {style(title, fg=self.theme.subheads, bold=True)}")
        if subtitle:
            print(f"  {style(subtitle, fg=self.theme.dim, italic=True)}")
        print(f"{style('═' * w, fg=self.theme.accent, bold=True)}\n")
