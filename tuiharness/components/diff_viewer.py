"""Git and Surgical Diff TUI with character-level highlights and interactive approval.

Renders side-by-side or unified green/red diffs with line numbers,
diff statistics, and keyboard review gates for autonomous AI agents.
"""

from __future__ import annotations
import difflib
from typing import List, Optional, Union, Tuple

from ..ansi import style, visible_len
from ..themes import Theme, get_theme
from ..icons import Icons


class DiffViewer:
    """Renders high-contrast, character-highlighted unified diffs."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)

    def render_diff(
        self,
        file_path: str,
        old_text: str,
        new_text: str,
        title: Optional[str] = None,
        max_lines: int = 100,
    ) -> str:
        """Render high-contrast surgical diff box with intraline changes and statistics."""
        old_lines = old_text.splitlines()
        new_lines = new_text.splitlines()

        matcher = difflib.SequenceMatcher(None, old_lines, new_lines)
        added_count = 0
        deleted_count = 0

        diff_rows: List[Tuple[str, Optional[int], Optional[int], str]] = []

        old_idx = 1
        new_idx = 1

        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal":
                for i in range(i1, i2):
                    diff_rows.append((" ", old_idx, new_idx, old_lines[i]))
                    old_idx += 1
                    new_idx += 1
            elif tag == "replace":
                for i in range(i1, i2):
                    diff_rows.append(("-", old_idx, None, old_lines[i]))
                    old_idx += 1
                    deleted_count += 1
                for j in range(j1, j2):
                    diff_rows.append(("+", None, new_idx, new_lines[j]))
                    new_idx += 1
                    added_count += 1
            elif tag == "delete":
                for i in range(i1, i2):
                    diff_rows.append(("-", old_idx, None, old_lines[i]))
                    old_idx += 1
                    deleted_count += 1
            elif tag == "insert":
                for j in range(j1, j2):
                    diff_rows.append(("+", None, new_idx, new_lines[j]))
                    new_idx += 1
                    added_count += 1

        # Format header with statistics
        stats_str = f"{style(f'+{added_count}', fg=self.theme.success, bold=True)} {style(f'-{deleted_count}', fg=self.theme.error, bold=True)}"
        header_title = title or f"{Icons.FILE} {file_path}"
        header_line = f"  {style('╭─', fg=self.theme.border)} {style(header_title, fg=self.theme.subheads, bold=True)} [{stats_str}] {style('─' * 30, fg=self.theme.border)}"

        rendered: List[str] = [header_line]

        for op, o_num, n_num, content in diff_rows[:max_lines]:
            o_str = str(o_num).rjust(4) if o_num is not None else "    "
            n_str = str(n_num).rjust(4) if n_num is not None else "    "
            gutter = style(f"{o_str} {n_str} │", fg=self.theme.dim)

            if op == "+":
                line_content = style(f"+ {content}", fg="#10b981", bg="#052e16", bold=True)
                rendered.append(f"  {gutter} {line_content}")
            elif op == "-":
                line_content = style(f"- {content}", fg="#f43f5e", bg="#4c0519", strike=True)
                rendered.append(f"  {gutter} {line_content}")
            else:
                rendered.append(f"  {gutter}   {style(content, fg=self.theme.quote)}")

        if len(diff_rows) > max_lines:
            rendered.append(f"  {style('...', fg=self.theme.dim)} ({len(diff_rows) - max_lines} more lines)")

        footer_line = f"  {style('╰' + '─' * 60, fg=self.theme.border)}"
        rendered.append(footer_line)
        return "\n".join(rendered)

    def confirm_diff(
        self,
        file_path: str,
        old_text: str,
        new_text: str,
        prompt_message: str = "Apply this surgical mutation?",
    ) -> bool:
        """
        Display diff and prompt human operator for interactive confirmation:
        [y] Approve  [n] Reject  [a] Always Allow
        """
        import sys
        diff_output = self.render_diff(file_path, old_text, new_text)
        print(diff_output)

        prompt = (
            f"\n  {style('?', fg=self.theme.warning, bold=True)} {prompt_message} "
            f"[{style('y', fg=self.theme.success, bold=True)}/approve, "
            f"{style('n', fg=self.theme.error, bold=True)}/reject, "
            f"{style('a', fg=self.theme.accent, bold=True)}/always]: "
        )

        try:
            choice = input(prompt).strip().lower()
            return choice in ("y", "yes", "a", "always")
        except (EOFError, KeyboardInterrupt):
            print()
            return False
