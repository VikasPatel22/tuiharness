"""KaTeX / LaTeX Math-to-Unicode Formula Renderer for TUIHarness.

Translates LaTeX mathematical expressions into crisp Unicode typography
with TrueColor styling and superscript/subscript transformation.
"""

from __future__ import annotations
import re
from typing import Dict, Union
from .ansi import style
from .themes import Theme, get_theme

# Greek letter translation table
GREEK_SYMBOLS: Dict[str, str] = {
    r"\alpha": "α", r"\beta": "β", r"\gamma": "γ", r"\delta": "δ",
    r"\epsilon": "ε", r"\zeta": "ζ", r"\eta": "η", r"\theta": "θ",
    r"\iota": "ι", r"\kappa": "κ", r"\lambda": "λ", r"\mu": "μ",
    r"\nu": "ν", r"\xi": "ξ", r"\pi": "π", r"\rho": "ρ",
    r"\sigma": "σ", r"\tau": "τ", r"\upsilon": "υ", r"\phi": "φ",
    r"\chi": "χ", r"\psi": "ψ", r"\omega": "ω",
    r"\Gamma": "Γ", r"\Delta": "Δ", r"\Theta": "Θ", r"\Lambda": "Λ",
    r"\Xi": "Ξ", r"\Pi": "Π", r"\Sigma": "Σ", r"\Phi": "Φ",
    r"\Psi": "Ψ", r"\Omega": "Ω",
}

# Mathematical operators and symbols
MATH_SYMBOLS: Dict[str, str] = {
    r"\sum": "∑", r"\int": "∫", r"\prod": "∏", r"\infty": "∞",
    r"\pm": "±", r"\mp": "∓", r"\times": "×", r"\div": "÷",
    r"\cdot": "·", r"\circ": "∘", r"\bullet": "•",
    r"\leq": "≤", r"\geq": "≥", r"\neq": "≠", r"\approx": "≈",
    r"\equiv": "≡", r"\sim": "∼", r"\propto": "∝",
    r"\in": "∈", r"\notin": "∉", r"\subset": "⊂", r"\subseteq": "⊆",
    r"\cup": "∪", r"\cap": "∩", r"\forall": "∀", r"\exists": "∃",
    r"\to": "→", r"\rightarrow": "→", r"\leftarrow": "←",
    r"\implies": "⇒", r"\iff": "⇔", r"\partial": "∂", r"\nabla": "∇",
    r"\mathbb{R}": "ℝ", r"\mathbb{N}": "ℕ", r"\mathbb{Z}": "ℤ",
    r"\mathbb{C}": "ℂ", r"\mathcal{L}": "ℒ", r"\mathcal{O}": "𝒪",
    r"\hbar": "ℏ", r"\quad": "  ", r"\qquad": "    ",
    r"\left": "", r"\right": "",
}

# Superscript mapping
SUPERSCRIPTS: Dict[str, str] = {
    "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴",
    "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹",
    "+": "⁺", "-": "⁻", "=": "⁼", "(": "⁽", ")": "⁾",
    "n": "ⁿ", "i": "ⁱ", "x": "ˣ", "y": "ʸ", "t": "ᵗ", "a": "ᵃ", "b": "ᵇ",
}

# Subscript mapping
SUBSCRIPTS: Dict[str, str] = {
    "0": "₀", "1": "₁", "2": "₂", "3": "₃", "4": "₄",
    "5": "₅", "6": "₆", "7": "₇", "8": "₈", "9": "₉",
    "+": "₊", "-": "₋", "=": "₌", "(": "₍", ")": "₎",
    "a": "ₐ", "e": "ₑ", "i": "ᵢ", "j": "ⱼ", "k": "ₖ",
    "n": "ₙ", "m": "ₘ", "o": "ₒ", "p": "ₚ", "r": "ᵣ",
    "s": "ₛ", "t": "ₜ", "u": "ᵤ", "v": "ᵥ", "x": "ₓ",
}


def _replace_super(match: re.Match) -> str:
    val = match.group(1) or match.group(2)
    return "".join(SUPERSCRIPTS.get(c, c) for c in val)


def _replace_sub(match: re.Match) -> str:
    val = match.group(1) or match.group(2)
    return "".join(SUBSCRIPTS.get(c, c) for c in val)


def render_latex_to_unicode(latex_str: str) -> str:
    """Translate raw LaTeX formula string into a Unicode representation."""
    res = latex_str.strip()

    # Fractions: \frac{a}{b} -> (a / b)
    res = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"(\1 / \2)", res)

    # Square roots: \sqrt{x} -> √(x)
    res = re.sub(r"\\sqrt\{([^{}]+)\}", r"√(\1)", res)

    # Norms: \|x\| -> ||x||
    res = res.replace(r"\|", "||")

    # Replace Greek & Math symbols
    for k, v in GREEK_SYMBOLS.items():
        res = res.replace(k, v)
    for k, v in MATH_SYMBOLS.items():
        res = res.replace(k, v)

    # Convert superscripts: ^{abc} or ^a
    res = re.sub(r"\^{([^{}]+)}|\^([a-zA-Z0-9+\-=()])", _replace_super, res)

    # Convert subscripts: _{abc} or _a
    res = re.sub(r"_{([^{}]+)}|_([a-zA-Z0-9+\-=()])", _replace_sub, res)

    # Clean redundant braces
    res = re.sub(r"[{}]", "", res)
    return res


def format_math_block(formula: str, theme: Union[str, Theme] = "cyberpunk") -> str:
    """Render a standalone LaTeX equation block centered inside a subtle border box."""
    t = get_theme(theme)
    clean_eq = render_latex_to_unicode(formula)
    styled_eq = style(f"  {clean_eq}  ", fg=t.math, italic=True, bold=True)
    box_border = style("─" * (len(clean_eq) + 6), fg=t.border)

    lines = [
        f"  {style('╭', fg=t.border)}{box_border}{style('╮', fg=t.border)}",
        f"  {style('│', fg=t.border)}   {styled_eq}   {style('│', fg=t.border)}",
        f"  {style('╰', fg=t.border)}{box_border}{style('╯', fg=t.border)}",
    ]
    return "\n".join(lines)


def format_inline_math(formula: str, theme: Union[str, Theme] = "cyberpunk") -> str:
    """Render an inline LaTeX formula with glowing italic math styling."""
    t = get_theme(theme)
    clean_eq = render_latex_to_unicode(formula)
    return style(clean_eq, fg=t.math, italic=True)
