"""High-performance Terminal Table Component with custom alignments and borders.

Renders rich tabular data with auto-sizing columns, text alignment,
zebra row striping, and cybernetic borders.
"""

from __future__ import annotations
from typing import List, Optional, Union, Dict, Any

from ..ansi import style, visible_len, strip_ansi
from ..themes import Theme, get_theme


BORDER_STYLES = {
    "rounded": {
        "tl": "╭", "tr": "╮", "bl": "╰", "br": "╯",
        "h": "─", "v": "│",
        "t_top": "┬", "t_bot": "┴", "t_left": "├", "t_right": "┤", "cross": "┼"
    },
    "heavy": {
        "tl": "┏", "tr": "┓", "bl": "┗", "br": "┛",
        "h": "━", "v": "┃",
        "t_top": "┳", "t_bot": "┻", "t_left": "┣", "t_right": "┫", "cross": "╋"
    },
    "double": {
        "tl": "╔", "tr": "╗", "bl": "╚", "br": "╝",
        "h": "═", "v": "║",
        "t_top": "╦", "t_bot": "╩", "t_left": "╠", "t_right": "╣", "cross": "╬"
    },
    "ascii": {
        "tl": "+", "tr": "+", "bl": "+", "br": "+",
        "h": "-", "v": "|",
        "t_top": "+", "t_bot": "+", "t_left": "+", "t_right": "+", "cross": "+"
    },
    "minimal": {
        "tl": " ", "tr": " ", "bl": " ", "br": " ",
        "h": "─", "v": " ",
        "t_top": " ", "t_bot": " ", "t_left": " ", "t_right": " ", "cross": " "
    },
}


class Table:
    """Rich terminal table with column auto-sizing and cybernetic styling."""

    def __init__(
        self,
        headers: Optional[List[str]] = None,
        border_style: str = "rounded",
        theme: Union[str, Theme] = "cyberpunk",
        zebra: bool = False,
    ):
        self.headers: List[str] = headers or []
        self.rows: List[List[str]] = []
        self.alignments: List[str] = []  # "left", "center", "right"
        self.border = BORDER_STYLES.get(border_style, BORDER_STYLES["rounded"])
        self.theme = get_theme(theme)
        self.zebra = zebra

    def add_column(self, header: str, align: str = "left") -> Table:
        """Add a column header with alignment."""
        self.headers.append(header)
        self.alignments.append(align.lower())
        return self

    def add_row(self, *cells: Any) -> Table:
        """Add a row of cells to the table."""
        self.rows.append([str(c) for c in cells])
        return self

    def _format_cell(self, text: str, width: int, align: str) -> str:
        """Format and pad a single cell adhering to visible string length."""
        vis = visible_len(text)
        padding = max(0, width - vis)
        if align == "right":
            return (" " * padding) + text
        elif align == "center":
            left_pad = padding // 2
            right_pad = padding - left_pad
            return (" " * left_pad) + text + (" " * right_pad)
        else:  # left
            return text + (" " * padding)

    def render(self) -> str:
        """Render the complete styled table to string."""
        if not self.headers and not self.rows:
            return ""

        num_cols = len(self.headers) if self.headers else len(self.rows[0])
        # Ensure alignments list length matches column count
        while len(self.alignments) < num_cols:
            self.alignments.append("left")

        # Compute column widths
        col_widths = [0] * num_cols
        for i, h in enumerate(self.headers):
            col_widths[i] = max(col_widths[i], visible_len(h))

        for row in self.rows:
            for i, cell in enumerate(row[:num_cols]):
                col_widths[i] = max(col_widths[i], visible_len(cell))

        # Add 2 spaces padding (1 left, 1 right)
        padded_widths = [w + 2 for w in col_widths]

        b = self.border
        b_color = self.theme.border

        lines: List[str] = []

        # Top border
        if b["tl"] != " ":
            top_segments = [b["h"] * pw for pw in padded_widths]
            lines.append(f"  {style(b['tl'] + b['t_top'].join(top_segments) + b['tr'], fg=b_color)}")

        # Headers
        if self.headers:
            hdr_cells = []
            for i, h in enumerate(self.headers):
                cell_text = self._format_cell(h, padded_widths[i] - 2, self.alignments[i])
                hdr_cells.append(f" {style(cell_text, fg=self.theme.h1, bold=True)} ")
            lines.append(f"  {style(b['v'], fg=b_color)}{style(b['v'], fg=b_color).join(hdr_cells)}{style(b['v'], fg=b_color)}")

            # Header separator
            mid_segments = [b["h"] * pw for pw in padded_widths]
            lines.append(f"  {style(b['t_left'] + b['cross'].join(mid_segments) + b['t_right'], fg=b_color)}")

        # Data Rows
        for r_idx, row in enumerate(self.rows):
            row_cells = []
            is_alt = self.zebra and (r_idx % 2 == 1)

            for i in range(num_cols):
                raw_val = row[i] if i < len(row) else ""
                cell_formatted = self._format_cell(raw_val, padded_widths[i] - 2, self.alignments[i])
                row_cells.append(f" {cell_formatted} ")

            row_str = f"  {style(b['v'], fg=b_color)}{style(b['v'], fg=b_color).join(row_cells)}{style(b['v'], fg=b_color)}"
            lines.append(row_str)

        # Bottom border
        if b["bl"] != " ":
            bot_segments = [b["h"] * pw for pw in padded_widths]
            lines.append(f"  {style(b['bl'] + b['t_bot'].join(bot_segments) + b['br'], fg=b_color)}")

        return "\n".join(lines)
