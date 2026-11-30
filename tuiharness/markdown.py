"""GitHub-Flavored Markdown and KaTeX math renderer for TUIHarness.

Renders headings, lists, tables, code blocks, alerts, and formulas
with developer-customizable TrueColor palettes.
"""

from __future__ import annotations
import re
from typing import List, Union

from .ansi import style, visible_len
from .themes import Theme, get_theme
from .icons import Icons
from .math_renderer import format_math_block, format_inline_math


class MarkdownRenderer:
    """Parses and renders formatted Markdown and LaTeX text to terminal ANSI."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)

    def render(self, md_text: str) -> str:
        """Render complete Markdown document string to styled terminal text."""
        lines = md_text.strip().splitlines()
        rendered_lines: List[str] = []

        in_code_block = False
        code_block_lines: List[str] = []
        code_lang = ""

        in_math_block = False
        math_block_lines: List[str] = []

        i = 0
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()

            # 1. Fenced Code Block Handler
            if stripped.startswith("```"):
                if not in_code_block:
                    in_code_block = True
                    code_lang = stripped[3:].strip()
                    code_block_lines = []
                else:
                    in_code_block = False
                    rendered_lines.append(self._render_code_block(code_block_lines, code_lang))
                i += 1
                continue

            if in_code_block:
                code_block_lines.append(line)
                i += 1
                continue

            # 2. Block Math ($$...$$) Handler
            if stripped.startswith("$$"):
                if stripped.endswith("$$") and len(stripped) > 2:
                    formula = stripped[2:-2].strip()
                    rendered_lines.append(format_math_block(formula, theme=self.theme))
                    i += 1
                    continue
                elif not in_math_block:
                    in_math_block = True
                    math_block_lines = []
                    i += 1
                    continue
                else:
                    in_math_block = False
                    rendered_lines.append(format_math_block(" ".join(math_block_lines), theme=self.theme))
                    i += 1
                    continue

            if in_math_block:
                math_block_lines.append(line)
                i += 1
                continue

            # 3. Horizontal Rule
            if re.match(r"^(\*\*\*|---|___)$", stripped):
                rendered_lines.append(style("─" * 60, fg=self.theme.border))
                i += 1
                continue

            # 4. Headings
            if stripped.startswith("#"):
                heading_match = re.match(r"^(#{1,6})\s+(.*)$", stripped)
                if heading_match:
                    level = len(heading_match.group(1))
                    title = self._render_inlines(heading_match.group(2))
                    if level == 1:
                        rendered_lines.append(f"\n{style('━' * 60, fg=self.theme.h1)}")
                        rendered_lines.append(f"{style(f'# {title}', fg=self.theme.h1, bold=True)}")
                        rendered_lines.append(f"{style('━' * 60, fg=self.theme.h1)}")
                    elif level == 2:
                        rendered_lines.append(f"\n{style(f'## {title}', fg=self.theme.h2, bold=True)}")
                        rendered_lines.append(style("─" * 40, fg=self.theme.border))
                    else:
                        rendered_lines.append(f"\n{style(f'### {title}', fg=self.theme.h3, bold=True)}")
                    i += 1
                    continue

            # 5. Callouts / Blockquotes
            if stripped.startswith(">"):
                quote_text = stripped[1:].strip()
                # Check for GitHub callouts [!NOTE], [!TIP], [!WARNING], [!IMPORTANT]
                if quote_text.startswith("[!"):
                    callout_match = re.match(r"^\[!([A-Z]+)\]\s*(.*)$", quote_text)
                    if callout_match:
                        c_type = callout_match.group(1)
                        c_msg = callout_match.group(2)
                        badge_color = self.theme.info
                        icon = Icons.INFO
                        if c_type in ("WARNING", "CAUTION"):
                            badge_color = self.theme.warning
                            icon = Icons.WARNING
                        elif c_type in ("TIP", "IMPORTANT"):
                            badge_color = self.theme.success
                            icon = Icons.SPARKLE

                        header = style(f" {icon} {c_type} ", fg="#000000", bg=badge_color, bold=True)
                        rendered_lines.append(f"\n  {header} {self._render_inlines(c_msg)}")
                        i += 1
                        continue

                rendered_lines.append(f"  {style('│', fg=self.theme.quote)} {style(self._render_inlines(quote_text), fg=self.theme.quote, italic=True)}")
                i += 1
                continue

            # 6. Unordered Lists
            list_match = re.match(r"^(\s*)[-*+]\s+(.*)$", line)
            if list_match:
                indent = "  " * (len(list_match.group(1)) // 2 + 1)
                item = self._render_inlines(list_match.group(2))
                rendered_lines.append(f"{indent}{style(Icons.BULLET, fg=self.theme.bullets)} {item}")
                i += 1
                continue

            # 7. Ordered Lists
            num_match = re.match(r"^(\s*)(\d+)\.\s+(.*)$", line)
            if num_match:
                indent = "  " * (len(num_match.group(1)) // 2 + 1)
                num = num_match.group(2)
                item = self._render_inlines(num_match.group(3))
                rendered_lines.append(f"{indent}{style(f'{num}.', fg=self.theme.bullets, bold=True)} {item}")
                i += 1
                continue

            # 8. Markdown Table row detection
            if "|" in stripped and stripped.startswith("|") and stripped.endswith("|"):
                # Table parser
                table_lines = [stripped]
                while i + 1 < len(lines) and "|" in lines[i + 1]:
                    i += 1
                    table_lines.append(lines[i].strip())
                rendered_lines.append(self._render_table(table_lines))
                i += 1
                continue

            # Normal paragraph line
            rendered_lines.append(self._render_inlines(line))
            i += 1

        return "\n".join(rendered_lines)

    def _render_inlines(self, text: str) -> str:
        """Apply bold, italic, code, and inline LaTeX math."""
        # 1. Inline math: $formula$
        text = re.sub(r"\$([^$\n]+)\$", lambda m: format_inline_math(m.group(1), theme=self.theme), text)

        # 2. Inline code: `code`
        text = re.sub(
            r"`([^`]+)`",
            lambda m: style(f" {m.group(1)} ", fg=self.theme.code, bg=self.theme.code_bg, bold=True),
            text,
        )

        # 3. Bold: **text** or __text__
        text = re.sub(r"\*\*([^*]+)\*\*|__([^_]+)__", lambda m: style(m.group(1) or m.group(2), bold=True), text)

        # 4. Italic: *text* or _text_
        text = re.sub(r"\*([^*]+)\*|_([^_]+)_", lambda m: style(m.group(1) or m.group(2), italic=True), text)

        # 5. Strikethrough: ~~text~~
        text = re.sub(r"~~([^~]+)~~", lambda m: style(m.group(1), strike=True), text)
        return text

    def _render_code_block(self, lines: List[str], lang: str) -> str:
        """Render syntax-highlighted code block with rounded border box."""
        lang_badge = f" [ {lang.upper() or 'CODE'} ] " if lang else " [ CODE ] "
        max_w = max(50, *(visible_len(l) for l in lines)) if lines else 50
        border_w = max_w + 4

        header = f"  {style('╭', fg=self.theme.border)}{style(lang_badge, fg=self.theme.accent, bold=True)}{style('─' * (border_w - len(lang_badge) - 2), fg=self.theme.border)}{style('╮', fg=self.theme.border)}"
        footer = f"  {style('╰', fg=self.theme.border)}{style('─' * (border_w - 2), fg=self.theme.border)}{style('╯', fg=self.theme.border)}"

        content_lines = []
        for l in lines:
            styled_code = style(l, fg=self.theme.code)
            padding = " " * (max_w - visible_len(l))
            content_lines.append(f"  {style('│', fg=self.theme.border)}  {styled_code}{padding}  {style('│', fg=self.theme.border)}")

        return "\n".join([header] + content_lines + [footer])

    def _render_table(self, lines: List[str]) -> str:
        """Render Markdown table with aligned columns and border frame."""
        rows = [[c.strip() for c in l.split("|")[1:-1]] for l in lines]
        if len(rows) < 2:
            return "\n".join(lines)

        headers = rows[0]
        # Skip separator row if it contains dashes
        data_rows = [r for r in rows[1:] if not all(re.match(r"^[-:]+$", c) for c in r)]

        col_widths = [len(h) for h in headers]
        for row in data_rows:
            for idx, cell in enumerate(row):
                if idx < len(col_widths):
                    col_widths[idx] = max(col_widths[idx], len(cell))

        def make_row(cells, is_header=False):
            rendered_cells = []
            for idx, c in enumerate(cells):
                w = col_widths[idx] if idx < len(col_widths) else len(c)
                val = c.ljust(w)
                if is_header:
                    rendered_cells.append(style(f" {val} ", fg=self.theme.subheads, bold=True))
                else:
                    rendered_cells.append(style(f" {val} ", fg=self.theme.dim))
            return f"  {style('│', fg=self.theme.border)}" + style("│", fg=self.theme.border).join(rendered_cells) + f"{style('│', fg=self.theme.border)}"

        sep_line = f"  {style('├', fg=self.theme.border)}" + style("┼", fg=self.theme.border).join(
            style("─" * (w + 2), fg=self.theme.border) for w in col_widths
        ) + f"{style('┤', fg=self.theme.border)}"

        top_line = f"  {style('╭', fg=self.theme.border)}" + style("┬", fg=self.theme.border).join(
            style("─" * (w + 2), fg=self.theme.border) for w in col_widths
        ) + f"{style('╮', fg=self.theme.border)}"

        bottom_line = f"  {style('╰', fg=self.theme.border)}" + style("┴", fg=self.theme.border).join(
            style("─" * (w + 2), fg=self.theme.border) for w in col_widths
        ) + f"{style('╯', fg=self.theme.border)}"

        out = [top_line, make_row(headers, is_header=True), sep_line]
        for r in data_rows:
            out.append(make_row(r))
        out.append(bottom_line)
        return "\n".join(out)
