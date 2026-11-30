"""TUIHarness: Terminal User Interface, Shimmer Wave & Cybernetic Cockpit for Autonomous AI Agents."""

from __future__ import annotations

from .harness import TUIHarness
from .themes import Theme, THEMES, get_theme
from .icons import Icons, get_status_icon
from .spinners import Spinner, SpinnerDef, SPINNERS
from .shimmer import Shimmer
from .math_renderer import format_math_block, format_inline_math, render_latex_to_unicode
from .markdown import MarkdownRenderer
from .ansi import style, fg_color, bg_color, hex_to_rgb, lerp_color, strip_ansi, visible_len
from .components.diff_viewer import DiffViewer
from .components.tree import StepTree, TreeNode
from .components.stream_renderer import StreamRenderer
from .components.hud import StatusHUD, AudioHUD
from .components.thinking import ThinkingBox, ThinkingContext
from .components.table import Table, BORDER_STYLES
from .components.panel import Panel, MetricsCard
from .components.prompt import Prompt

__version__ = "0.1.0"
__author__ = "TUIHarness Core Team"
__license__ = "MIT"

__all__ = [
    "TUIHarness",
    "Theme",
    "THEMES",
    "get_theme",
    "Icons",
    "get_status_icon",
    "Spinner",
    "SpinnerDef",
    "SPINNERS",
    "Shimmer",
    "format_math_block",
    "format_inline_math",
    "render_latex_to_unicode",
    "MarkdownRenderer",
    "DiffViewer",
    "StepTree",
    "TreeNode",
    "StreamRenderer",
    "StatusHUD",
    "AudioHUD",
    "ThinkingBox",
    "ThinkingContext",
    "Table",
    "BORDER_STYLES",
    "Panel",
    "MetricsCard",
    "Prompt",
    "style",
    "fg_color",
    "bg_color",
    "hex_to_rgb",
    "lerp_color",
    "strip_ansi",
    "visible_len",
]
