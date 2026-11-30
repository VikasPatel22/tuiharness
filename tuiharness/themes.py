"""Color themes and developer customization engine for TUIHarness."""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Union


@dataclass
class Theme:
    """
    Developer-customizable color theme for TUIHarness.
    All colors accept Hex strings (#RRGGBB) or (R, G, B) tuples.
    """
    name: str = "custom"
    h1: str = "#38bdf8"               # Electric sky cyan
    h2: str = "#a3e635"               # Acid lime
    h3: str = "#c084fc"               # Pastel violet
    subheads: str = "#f8fafc"         # Crisp silver white
    bullets: str = "#facc15"          # Golden yellow
    math: str = "#67e8f9"             # Glowing aqua italic
    code: str = "#fb923c"             # Tangerine orange
    code_bg: str = "#1e293b"          # Slate dark background
    quote: str = "#94a3b8"            # Muted slate
    accent: str = "#38bdf8"           # Primary accent
    dim: str = "#64748b"              # Secondary dimmed text
    success: str = "#10b981"          # Emerald green
    warning: str = "#f59e0b"          # Amber alert
    error: str = "#ef4444"            # Crimson error
    info: str = "#60a5fa"             # Sky blue
    border: str = "#334155"           # Box border slate
    shimmer_gradient: List[str] = field(
        default_factory=lambda: ["#38bdf8", "#818cf8", "#c084fc", "#f472b6", "#38bdf8"]
    )


THEMES: Dict[str, Theme] = {
    "cyberpunk": Theme(
        name="cyberpunk",
        h1="#38bdf8",
        h2="#a3e635",
        h3="#c084fc",
        subheads="#f8fafc",
        bullets="#facc15",
        math="#67e8f9",
        code="#f472b6",
        code_bg="#0f172a",
        quote="#94a3b8",
        accent="#a3e635",
        dim="#64748b",
        success="#10b981",
        warning="#fbbf24",
        error="#f43f5e",
        info="#38bdf8",
        border="#1e293b",
        shimmer_gradient=["#38bdf8", "#a3e635", "#c084fc", "#f472b6", "#38bdf8"],
    ),
    "monokai_pro": Theme(
        name="monokai_pro",
        h1="#ffd866",
        h2="#fc9867",
        h3="#a9dc76",
        subheads="#fcfcfa",
        bullets="#78dce8",
        math="#ab9df2",
        code="#ff6188",
        code_bg="#221f22",
        quote="#727072",
        accent="#ffd866",
        dim="#939293",
        success="#a9dc76",
        warning="#fc9867",
        error="#ff6188",
        info="#78dce8",
        border="#403e41",
        shimmer_gradient=["#ffd866", "#fc9867", "#ff6188", "#ab9df2", "#78dce8"],
    ),
    "dracula": Theme(
        name="dracula",
        h1="#bd93f9",
        h2="#8be9fd",
        h3="#50fa7b",
        subheads="#f8f8f2",
        bullets="#ffb86c",
        math="#ff79c6",
        code="#f1fa8c",
        code_bg="#282a36",
        quote="#6272a4",
        accent="#bd93f9",
        dim="#6272a4",
        success="#50fa7b",
        warning="#ffb86c",
        error="#ff5555",
        info="#8be9fd",
        border="#44475a",
        shimmer_gradient=["#bd93f9", "#ff79c6", "#8be9fd", "#50fa7b", "#bd93f9"],
    ),
    "nord": Theme(
        name="nord",
        h1="#88c0d0",
        h2="#81a1c1",
        h3="#b48ead",
        subheads="#eceff4",
        bullets="#ebcb8b",
        math="#8fbcbb",
        code="#d08770",
        code_bg="#2e3440",
        quote="#4c566a",
        accent="#88c0d0",
        dim="#4c566a",
        success="#a3be8c",
        warning="#ebcb8b",
        error="#bf616a",
        info="#81a1c1",
        border="#3b4252",
        shimmer_gradient=["#88c0d0", "#81a1c1", "#5e81ac", "#b48ead", "#88c0d0"],
    ),
    "matrix": Theme(
        name="matrix",
        h1="#00ff66",
        h2="#33ff77",
        h3="#66ff99",
        subheads="#e0ffe0",
        bullets="#00cc44",
        math="#88ffaa",
        code="#00ff44",
        code_bg="#051508",
        quote="#008822",
        accent="#00ff66",
        dim="#005511",
        success="#00ff66",
        warning="#ffff00",
        error="#ff2222",
        info="#00eeff",
        border="#004411",
        shimmer_gradient=["#00ff66", "#33ff77", "#88ffaa", "#00ff44", "#00ff66"],
    ),
    "minimal": Theme(
        name="minimal",
        h1="#ffffff",
        h2="#e2e8f0",
        h3="#cbd5e1",
        subheads="#f8fafc",
        bullets="#94a3b8",
        math="#ffffff",
        code="#f1f5f9",
        code_bg="#1e293b",
        quote="#64748b",
        accent="#ffffff",
        dim="#475569",
        success="#10b981",
        warning="#f59e0b",
        error="#ef4444",
        info="#3b82f6",
        border="#475569",
        shimmer_gradient=["#ffffff", "#94a3b8", "#64748b", "#94a3b8", "#ffffff"],
    ),
}


def get_theme(theme_or_name: Union[str, Theme]) -> Theme:
    """Retrieve Theme instance by name or return existing Theme."""
    if isinstance(theme_or_name, Theme):
        return theme_or_name
    return THEMES.get(theme_or_name.lower(), THEMES["cyberpunk"])
