"""Git and Surgical Diff TUI with character-level highlights, side-by-side view, and interactive approval.

Renders side-by-side or unified green/red diffs with line numbers,
diff statistics, intraline word-level highlights, and keyboard review gates
for autonomous AI agents and developer CLIs.
"""

from __future__ import annotations
import difflib
import os
import shutil
import subprocess
from typing import List, Optional, Union, Tuple, Dict, Any

from ..ansi import style, visible_len, strip_ansi
from ..themes import Theme, get_theme
from ..icons import Icons


class DiffViewer:
    """Renders high-contrast, character-highlighted unified and side-by-side diffs."""

    def __init__(self, theme: Union[str, Theme] = "cyberpunk"):
        self.theme = get_theme(theme)

    def _highlight_intraline(
        self, old_str: str, new_str: str
    ) -> Tuple[str, str]:
        """Compute character/word level differences between two lines.

        Returns (styled_old_line, styled_new_line) with the differing
        words highlighted with contrasting bright backgrounds.
        """
        old_words = old_str.split(" ")
        new_words = new_str.split(" ")

        matcher = difflib.SequenceMatcher(None, old_words, new_words)
        old_parts: List[str] = []
        new_parts: List[str] = []

        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal":
                old_parts.append(style(" ".join(old_words[i1:i2]), fg="#fca5a5"))
                new_parts.append(style(" ".join(new_words[j1:j2]), fg="#86efac"))
            elif tag == "replace":
                del_chunk = " ".join(old_words[i1:i2])
                add_chunk = " ".join(new_words[j1:j2])
                old_parts.append(style(del_chunk, fg="#ffffff", bg="#881337", bold=True, strike=True))
                new_parts.append(style(add_chunk, fg="#ffffff", bg="#065f46", bold=True))
            elif tag == "delete":
                del_chunk = " ".join(old_words[i1:i2])
                old_parts.append(style(del_chunk, fg="#ffffff", bg="#881337", bold=True, strike=True))
            elif tag == "insert":
                add_chunk = " ".join(new_words[j1:j2])
                new_parts.append(style(add_chunk, fg="#ffffff", bg="#065f46", bold=True))

        return " ".join(old_parts), " ".join(new_parts)

    def render_diff(
        self,
        file_path: str,
        old_text: str,
        new_text: str,
        title: Optional[str] = None,
        max_lines: int = 150,
        highlight_intraline: bool = True,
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
                # Check for single-line replacement to do intraline highlighting
                if highlight_intraline and (i2 - i1 == 1) and (j2 - j1 == 1):
                    h_old, h_new = self._highlight_intraline(old_lines[i1], new_lines[j1])
                    diff_rows.append(("-", old_idx, None, h_old))
                    old_idx += 1
                    deleted_count += 1
                    diff_rows.append(("+", None, new_idx, h_new))
                    new_idx += 1
                    added_count += 1
                else:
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

        # Format header with statistics and visual bar
        total_changes = added_count + deleted_count
        bar_len = 10
        if total_changes > 0:
            add_bars = int((added_count / total_changes) * bar_len)
            del_bars = bar_len - add_bars
            diff_bar = f"{style('■' * add_bars, fg=self.theme.success)}{style('■' * del_bars, fg=self.theme.error)}"
        else:
            diff_bar = style("■" * bar_len, fg=self.theme.dim)

        stats_str = f"{style(f'+{added_count}', fg=self.theme.success, bold=True)} {style(f'-{deleted_count}', fg=self.theme.error, bold=True)} [{diff_bar}]"
        header_title = title or f"{Icons.FILE} {file_path}"
        header_line = f"  {style('╭─', fg=self.theme.border)} {style(header_title, fg=self.theme.subheads, bold=True)} {stats_str} {style('─' * 20, fg=self.theme.border)}"

        rendered: List[str] = [header_line]

        for op, o_num, n_num, content in diff_rows[:max_lines]:
            o_str = str(o_num).rjust(4) if o_num is not None else "    "
            n_str = str(n_num).rjust(4) if n_num is not None else "    "
            gutter = style(f"{o_str} {n_str} │", fg=self.theme.dim)

            if op == "+":
                if "\x1b[" in content:
                    # Already highlighted
                    line_content = f"{style('+', fg='#10b981', bold=True)} {content}"
                else:
                    line_content = style(f"+ {content}", fg="#10b981", bg="#052e16", bold=True)
                rendered.append(f"  {gutter} {line_content}")
            elif op == "-":
                if "\x1b[" in content:
                    line_content = f"{style('-', fg='#f43f5e', bold=True)} {content}"
                else:
                    line_content = style(f"- {content}", fg="#f43f5e", bg="#4c0519", strike=True)
                rendered.append(f"  {gutter} {line_content}")
            else:
                rendered.append(f"  {gutter}   {style(content, fg=self.theme.quote)}")

        if len(diff_rows) > max_lines:
            rendered.append(f"  {style('...', fg=self.theme.dim)} ({len(diff_rows) - max_lines} more lines hidden)")

        footer_line = f"  {style('╰' + '─' * 60, fg=self.theme.border)}"
        rendered.append(footer_line)
        return "\n".join(rendered)

    def render_side_by_side(
        self,
        file_path: str,
        old_text: str,
        new_text: str,
        width: int = 100,
        max_lines: int = 150,
    ) -> str:
        """Render two-column side-by-side diff (Left: Old, Right: New)."""
        old_lines = old_text.splitlines()
        new_lines = new_text.splitlines()

        matcher = difflib.SequenceMatcher(None, old_lines, new_lines)
        col_w = max(20, (width - 12) // 2)

        header_title = f"{Icons.FILE} {file_path} (Side-by-Side)"
        top = f"  {style('╭─', fg=self.theme.border)} {style(header_title, fg=self.theme.subheads, bold=True)} {style('─' * (width - visible_len(header_title) - 6), fg=self.theme.border)}"
        sub_hdr = f"  {style('│', fg=self.theme.border)}  {style('ORIGINAL / CURRENT'.ljust(col_w), fg=self.theme.error, bold=True)} │  {style('PROPOSED MUTATION'.ljust(col_w), fg=self.theme.success, bold=True)} {style('│', fg=self.theme.border)}"
        divider = f"  {style('├─' + '─' * col_w + '──┼──' + '─' * col_w + '─┤', fg=self.theme.border)}"

        rows: List[str] = [top, sub_hdr, divider]

        old_idx = 1
        new_idx = 1

        line_count = 0
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if line_count >= max_lines:
                rows.append(f"  {style('│', fg=self.theme.border)} ... ({len(old_lines) + len(new_lines) - line_count} lines truncated)")
                break

            if tag == "equal":
                for i, j in zip(range(i1, i2), range(j1, j2)):
                    o_l = old_lines[i][:col_w - 6].ljust(col_w)
                    n_l = new_lines[j][:col_w - 6].ljust(col_w)
                    rows.append(
                        f"  {style('│', fg=self.theme.border)} {style(str(old_idx).rjust(3), fg=self.theme.dim)} {style(o_l, fg=self.theme.quote)} │ "
                        f"{style(str(new_idx).rjust(3), fg=self.theme.dim)} {style(n_l, fg=self.theme.quote)} {style('│', fg=self.theme.border)}"
                    )
                    old_idx += 1
                    new_idx += 1
                    line_count += 1
            elif tag in ("replace", "delete", "insert"):
                len_old = i2 - i1
                len_new = j2 - j1
                max_len = max(len_old, len_new)
                for k in range(max_len):
                    if k < len_old:
                        o_line = old_lines[i1 + k]
                        o_num = str(old_idx).rjust(3)
                        old_idx += 1
                        o_styled = style(f"- {o_line[:col_w-7]}".ljust(col_w), fg="#f43f5e", bg="#4c0519")
                    else:
                        o_num = "   "
                        o_styled = " " * col_w

                    if k < len_new:
                        n_line = new_lines[j1 + k]
                        n_num = str(new_idx).rjust(3)
                        new_idx += 1
                        n_styled = style(f"+ {n_line[:col_w-7]}".ljust(col_w), fg="#10b981", bg="#052e16")
                    else:
                        n_num = "   "
                        n_styled = " " * col_w

                    rows.append(
                        f"  {style('│', fg=self.theme.border)} {style(o_num, fg=self.theme.dim)} {o_styled} │ "
                        f"{style(n_num, fg=self.theme.dim)} {n_styled} {style('│', fg=self.theme.border)}"
                    )
                    line_count += 1

        rows.append(f"  {style('╰─' + '─' * col_w + '──┴──' + '─' * col_w + '─╯', fg=self.theme.border)}")
        return "\n".join(rows)

    def parse_and_render_patch(self, patch_text: str) -> str:
        """Parse raw unified git diff output (from git diff command) and render beautifully."""
        lines = patch_text.splitlines()
        rendered_files: List[str] = []
        current_file = ""
        old_lines: List[str] = []
        new_lines: List[str] = []

        def flush_current():
            nonlocal current_file, old_lines, new_lines
            if current_file:
                rendered_files.append(
                    self.render_diff(
                        current_file,
                        "\n".join(old_lines),
                        "\n".join(new_lines),
                    )
                )
                old_lines = []
                new_lines = []
                current_file = ""

        for line in lines:
            if line.startswith("diff --git"):
                flush_current()
                parts = line.split(" ")
                if len(parts) >= 4:
                    current_file = parts[3].lstrip("b/")
                else:
                    current_file = "git_patch"
            elif line.startswith("+++ b/"):
                current_file = line[6:]
            elif line.startswith("@@"):
                continue
            elif line.startswith("+") and not line.startswith("+++"):
                new_lines.append(line[1:])
            elif line.startswith("-") and not line.startswith("---"):
                old_lines.append(line[1:])
            elif line.startswith(" "):
                old_lines.append(line[1:])
                new_lines.append(line[1:])

        flush_current()
        if not rendered_files:
            return style(f"  {Icons.INFO} No differences detected in patch.", fg=self.theme.dim)
        return "\n\n".join(rendered_files)

    def render_git_repo_diff(
        self,
        repo_dir: str = ".",
        staged: bool = False,
        side_by_side: bool = False,
        max_files: int = 20,
    ) -> str:
        """Fetch and render live git diff from the current repository."""
        cmd = ["git", "diff"]
        if staged:
            cmd.append("--staged")

        try:
            res = subprocess.run(
                cmd,
                cwd=repo_dir,
                capture_output=True,
                text=True,
                check=False,
            )
            patch = res.stdout.strip()
            if not patch:
                scope = "staged changes" if staged else "working tree changes"
                return f"\n  {style('✔', fg=self.theme.success, bold=True)} {style(f'No {scope} in git repository.', fg=self.theme.quote)}\n"

            # Parse stats
            stat_res = subprocess.run(
                cmd + ["--stat"],
                cwd=repo_dir,
                capture_output=True,
                text=True,
                check=False,
            )
            stat_header = f"  {style('Git Diff Summary:', fg=self.theme.subheads, bold=True)}\n"
            for s_line in stat_res.stdout.splitlines():
                stat_header += f"    {style(s_line, fg=self.theme.quote)}\n"

            rendered_diff = self.parse_and_render_patch(patch)
            return f"\n{stat_header}\n{rendered_diff}\n"
        except FileNotFoundError:
            return style(f"  {Icons.CROSS} Git executable not found on system path.", fg=self.theme.error)
        except Exception as e:
            return style(f"  {Icons.CROSS} Git diff execution error: {e}", fg=self.theme.error)

    def confirm_diff(
        self,
        file_path: str,
        old_text: str,
        new_text: str,
        prompt_message: str = "Apply this surgical mutation?",
    ) -> bool:
        """Display diff and prompt human operator for interactive confirmation:

        [y] Approve  [n] Reject  [a] Always Allow
        """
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
