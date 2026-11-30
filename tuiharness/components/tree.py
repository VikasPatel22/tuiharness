"""Hierarchical Agent Thought and Step Execution Tree for TUIHarness.

Renders nested agent cognitive triads (Explorer, Implementer, Verifier)
with status icons, latency timestamps, and TrueColor branching.
"""

from __future__ import annotations
import time
from typing import List, Optional, Union

from ..ansi import style
from ..themes import Theme, get_theme
from ..icons import Icons, get_status_icon


class TreeNode:
    """A node inside the hierarchical step execution tree."""

    def __init__(
        self,
        title: str,
        status: str = "pending",
        detail: Optional[str] = None,
        elapsed: Optional[str] = None,
        role: Optional[str] = None,
    ):
        self.title = title
        self.status = status
        self.detail = detail
        self.elapsed = elapsed
        self.role = role
        self.children: List[TreeNode] = []

    def add_child(
        self,
        title: str,
        status: str = "pending",
        detail: Optional[str] = None,
        elapsed: Optional[str] = None,
        role: Optional[str] = None,
    ) -> TreeNode:
        """Attach a sub-task or subagent step under this node."""
        child = TreeNode(title=title, status=status, detail=detail, elapsed=elapsed, role=role)
        self.children.append(child)
        return child

    def set_status(self, status: str, elapsed: Optional[str] = None, detail: Optional[str] = None) -> None:
        """Update node execution state."""
        self.status = status
        if elapsed is not None:
            self.elapsed = elapsed
        if detail is not None:
            self.detail = detail


class StepTree:
    """Reactive tree displaying hierarchical agent steps and execution progress."""

    def __init__(self, root_title: str, theme: Union[str, Theme] = "cyberpunk"):
        self.root_title = root_title
        self.theme = get_theme(theme)
        self.root_nodes: List[TreeNode] = []

    def add(
        self,
        title: str,
        status: str = "pending",
        detail: Optional[str] = None,
        elapsed: Optional[str] = None,
        role: Optional[str] = None,
    ) -> TreeNode:
        """Add a top-level step or agent triad phase to the tree."""
        node = TreeNode(title=title, status=status, detail=detail, elapsed=elapsed, role=role)
        self.root_nodes.append(node)
        return node

    def render(self) -> str:
        """Render complete styled hierarchical tree string."""
        lines = [f"{style('◇', fg=self.theme.accent, bold=True)} {style(self.root_title, fg=self.theme.subheads, bold=True)}"]

        for i, node in enumerate(self.root_nodes):
            is_last = (i == len(self.root_nodes) - 1)
            self._render_node(node, lines, prefix="", is_last=is_last)

        return "\n".join(lines)

    def _render_node(self, node: TreeNode, lines: List[str], prefix: str, is_last: bool) -> None:
        connector = Icons.BRANCH_LAST if is_last else Icons.BRANCH
        status_icon = get_status_icon(node.status)

        # Style status icon
        if node.status in ("done", "success", "passed"):
            status_str = style(status_icon, fg=self.theme.success, bold=True)
        elif node.status in ("working", "running", "active"):
            status_str = style(status_icon, fg=self.theme.accent, bold=True)
        elif node.status in ("failed", "error"):
            status_str = style(status_icon, fg=self.theme.error, bold=True)
        else:
            status_str = style(status_icon, fg=self.theme.dim)

        role_prefix = f"{style(f'[{node.role.upper()}] ', fg=self.theme.h3, bold=True)}" if node.role else ""
        title_str = style(node.title, fg=self.theme.subheads)

        meta_parts = []
        if node.elapsed:
            meta_parts.append(style(f"({node.elapsed})", fg=self.theme.dim))
        if node.detail:
            meta_parts.append(style(f"— {node.detail}", fg=self.theme.quote, italic=True))

        meta_str = f" {' '.join(meta_parts)}" if meta_parts else ""
        branch_colored = style(connector, fg=self.theme.border)

        lines.append(f"{prefix}{branch_colored}{status_str} {role_prefix}{title_str}{meta_str}")

        child_prefix = prefix + ("    " if is_last else style("│   ", fg=self.theme.border))
        for j, child in enumerate(node.children):
            c_is_last = (j == len(node.children) - 1)
            self._render_node(child, lines, prefix=child_prefix, is_last=c_is_last)
