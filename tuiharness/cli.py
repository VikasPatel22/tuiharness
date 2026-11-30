"""Developer CLI interface for TUIHarness.

Usage:
    tuiharness demo
    tuiharness diff [--staged] [--side-by-side] [--dir <path>]
    tuiharness spinners
    tuiharness shimmer
    tuiharness themes
    tuiharness table
    tuiharness metrics
    tuiharness benchmark
"""

from __future__ import annotations
import sys
import time
import argparse

from .harness import TUIHarness
from .spinners import SPINNERS
from .themes import THEMES
from .ansi import style


def run_demo() -> None:
    """Run interactive showcase of all TUIHarness features."""
    tui = TUIHarness(theme="cyberpunk")
    tui.banner("TUIHarness v0.1.0", "The Terminal UI & Shimmer Engine for Autonomous AI Agents")

    # 1. Shimmer Wave Animation
    print(style("1. Shimmer Wave Animation (24-bit TrueColor gradient):", fg=tui.theme.h2, bold=True))
    with tui.shimmer("Synthesizing multi-step reasoning plan across code repositories..."):
        time.sleep(1.5)
    print()

    # 2. Curated Spinners
    print(style("2. Spinners Showcase:", fg=tui.theme.h2, bold=True))
    with tui.spinner("dots", "Explorer scanning file tree..."):
        time.sleep(0.8)
    with tui.spinner("quantum", "Compiling AST mutation graph..."):
        time.sleep(0.8)
    with tui.spinner("cyber_hex", "LoopCircuit monitoring tool cycle..."):
        time.sleep(0.8)
    print()

    # 3. Agent Reasoning & Thinking Block
    print(style("3. Agent Chain-of-Thought (CoT) & Reasoning Block:", fg=tui.theme.h2, bold=True))
    thought = (
        "Analyzing AST diff for boundary conditions...\n"
        "Identified potential IndexError in buffer indexing when size == 0.\n"
        "Synthesizing clamp guard: max(0, min(size - 1, idx)).\n"
        "Verifying zero hallucination invariants with GroundAnchor engine."
    )
    print(tui.thinking(thought, duration_s=1.24, token_count=186))
    print()

    # 4. Reactive Step Execution Tree
    print(style("4. Reactive Agent Triad Execution Tree:", fg=tui.theme.h2, bold=True))
    tree = tui.tree("Refactoring Engine Microservice")
    exp = tree.add("Scan Repository Files", status="done", elapsed="42ms", role="explorer")
    exp.add_child("main.py (Read AST)", status="done", elapsed="12ms")
    exp.add_child("config.json (Read settings)", status="done", elapsed="8ms")
    imp = tree.add("Apply Surgical Diffs", status="working", detail="Writing target changes...", role="implementer")
    imp.add_child("Target: port = 8080 -> 9000", status="done", elapsed="15ms")
    ver = tree.add("Verify Zero Hallucinations", status="pending", role="verifier")
    print(tree.render())
    print()

    # 5. Surgical Diff Viewer (Intraline Word Highlight)
    print(style("5. Surgical Diff Viewer (Intraline Highlights):", fg=tui.theme.h2, bold=True))
    old_code = "def start_server(host: str = '127.0.0.1', port: int = 8080) -> None:\n    return run(host, port)"
    new_code = "def start_server(host: str = '0.0.0.0', port: int = 9000, secure: bool = True) -> None:\n    return run(host, port)"
    print(tui.diff("server/main.py", old_code, new_code))
    print()

    # 6. Side-by-Side Diff Viewer
    print(style("6. Side-by-Side Split Diff Viewer:", fg=tui.theme.h2, bold=True))
    print(tui.diff("server/main.py", old_code, new_code, side_by_side=True, width=90))
    print()

    # 7. Cybernetic Table
    print(style("7. Cybernetic Agent Roster Table:", fg=tui.theme.h2, bold=True))
    table = tui.table(headers=["Agent Role", "Subsystem", "Latency", "Status"], border_style="rounded", zebra=True)
    table.add_row("Explorer", "AST Parser", "42ms", style("ONLINE", fg=tui.theme.success, bold=True))
    table.add_row("Implementer", "Diff Engine", "15ms", style("BUSY", fg=tui.theme.warning, bold=True))
    table.add_row("Verifier", "GroundAnchor", "4ms", style("STANDBY", fg=tui.theme.accent))
    print(table.render())
    print()

    # 8. Telemetry Metrics Card
    print(style("8. LLM Telemetry Card:", fg=tui.theme.h2, bold=True))
    print(tui.metrics(
        model="claude-3-7-sonnet",
        latency_s=1.85,
        prompt_tokens=1420,
        completion_tokens=480,
        cost_usd=0.0114,
        cache_hit_rate=0.88,
    ))
    print()

    # 9. Markdown with KaTeX Math Formulation
    print(style("9. GitHub Markdown with Embedded KaTeX Math:", fg=tui.theme.h2, bold=True))
    md_sample = """
# Neural Harmonic Formulation
The acoustic pitch modulation is governed by:

$$ \\Delta F_0 = \\sum_{i=1}^N [ \\alpha_i \\cdot \\sqrt{\\theta_i} ] + \\lambda \\cdot \\|\\theta\\|^2 $$

### Optimization Directives:
- Parameter boundary: $\\theta \\in \\mathbb{R}^d$
- Convergence threshold: $\\epsilon \\leq 10^{-4}$
- Speedup multiplier: **21.3x real-time**

> [!TIP]
> TUIHarness handles parallel AI token streams without screen tearing.
"""
    tui.print_markdown(md_sample)
    print()

    # 10. Status HUD and Audio Waveform
    print(style("10. Cybernetic Status HUD & Audio Waveform:", fg=tui.theme.h2, bold=True))
    print(tui.hud(steps="4/25", cost="$0.02", memory="14.2 MB", circuit="NORMAL", grounded="99.8%"))
    print()
    amplitudes = [0.1, 0.3, 0.6, 0.9, 1.0, 0.8, 0.5, 0.2, 0.4, 0.7, 0.95, 0.6, 0.3, 0.1]
    print(f"  {tui.waveform(amplitudes, title='EdgeMind-Voice Output Stream')}")
    print()
    print(style("✔ Demo Completed Successfully!", fg=tui.theme.success, bold=True))


def run_git_diff_cli(staged: bool = False, side_by_side: bool = False, repo_dir: str = ".") -> None:
    """Run live git diff inspection in terminal."""
    tui = TUIHarness(theme="cyberpunk")
    diff_text = tui.git_diff(repo_dir=repo_dir, staged=staged, side_by_side=side_by_side)
    print(diff_text)


def run_table_demo() -> None:
    """Showcase different table border styles."""
    tui = TUIHarness(theme="cyberpunk")
    print(f"\n{style('=== Cybernetic Border Styles ===', fg=tui.theme.h1, bold=True)}\n")
    for b_style in ["rounded", "double", "heavy", "ascii", "minimal"]:
        print(style(f"Border Style: {b_style}", fg=tui.theme.subheads, bold=True))
        t = tui.table(["Column A", "Column B", "Status"], border_style=b_style)
        t.add_row("Metric Alpha", "14.2", "PASS")
        t.add_row("Metric Beta", "89.7", "PASS")
        print(t.render())
        print()


def run_metrics_demo() -> None:
    """Showcase LLM telemetry metrics."""
    tui = TUIHarness(theme="cyberpunk")
    print(tui.metrics(
        model="gemini-2.5-pro",
        latency_s=0.92,
        prompt_tokens=4200,
        completion_tokens=650,
        cost_usd=0.0078,
        cache_hit_rate=0.94,
    ))


def list_spinners() -> None:
    """Preview all 20+ available spinners."""
    tui = TUIHarness(theme="cyberpunk")
    print(f"\n{style('=== TUIHarness 20+ Spinner Catalog ===', fg=tui.theme.h1, bold=True)}\n")
    for name, sdef in SPINNERS.items():
        sample_frames = " ".join(sdef.frames[:min(8, len(sdef.frames))])
        print(f"• {style(name.ljust(16), fg=tui.theme.accent, bold=True)} {style(sample_frames, fg=tui.theme.subheads)} — {style(sdef.description, fg=tui.theme.dim)}")
    print()


def list_themes() -> None:
    """Preview all available themes."""
    print("\n=== Available TUIHarness Themes (6) ===\n")
    for name, th in THEMES.items():
        print(f"• {style(name.ljust(14), fg=th.h1, bold=True)} {style('H1', fg=th.h1)} {style('H2', fg=th.h2)} {style('H3', fg=th.h3)} {style('Bullets', fg=th.bullets)} {style('Math', fg=th.math)} {style('Code', fg=th.code)}")
    print()


def run_benchmark() -> None:
    """Measure TUI parsing and rendering latency."""
    tui = TUIHarness(theme="cyberpunk")
    print("\n=== Running TUIHarness Latency Benchmark (1,000 iterations) ===")

    # 1. LaTeX Math parse benchmark
    start = time.perf_counter()
    for _ in range(1000):
        tui.math(r"\Delta F_0 = \sum_{i=1}^N [ \alpha_i \cdot \sqrt{\theta_i} ] + \lambda \cdot \|\theta\|^2")
    math_p50 = (time.perf_counter() - start) / 1000 * 1000
    print(f"• LaTeX Math Parse Latency: {math_p50:.3f} ms / formula")

    # 2. Markdown render benchmark
    md_test = "# Heading\n- Item 1\n- Item 2\n`code block`\n**bold**"
    start = time.perf_counter()
    for _ in range(1000):
        tui.markdown(md_test)
    md_p50 = (time.perf_counter() - start) / 1000 * 1000
    print(f"• Markdown Render Latency:  {md_p50:.3f} ms / doc")

    # 3. Diff render benchmark
    old_t = "line 1\nline 2\nline 3"
    new_t = "line 1\nline 2 modified\nline 3\nline 4"
    start = time.perf_counter()
    for _ in range(1000):
        tui.diff("test.py", old_t, new_t)
    diff_p50 = (time.perf_counter() - start) / 1000 * 1000
    print(f"• Surgical Diff Latency:    {diff_p50:.3f} ms / diff")
    print("=== Benchmark Finished Successfully ===\n")


def main() -> None:
    """CLI entrypoint dispatcher."""
    parser = argparse.ArgumentParser(description="TUIHarness: Terminal UI & Shimmer Engine for Autonomous AI Agents")
    parser.add_argument(
        "command",
        nargs="?",
        default="demo",
        choices=["demo", "diff", "git-diff", "spinners", "shimmer", "themes", "table", "metrics", "benchmark"],
    )
    parser.add_argument("--staged", action="store_true", help="Inspect git staged changes")
    parser.add_argument("--side-by-side", action="store_true", help="Render diff in side-by-side mode")
    parser.add_argument("--dir", default=".", help="Repository directory (default: .)")
    args = parser.parse_args()

    if args.command == "demo":
        run_demo()
    elif args.command in ("diff", "git-diff"):
        run_git_diff_cli(staged=args.staged, side_by_side=args.side_by_side, repo_dir=args.dir)
    elif args.command == "spinners":
        list_spinners()
    elif args.command == "shimmer":
        tui = TUIHarness()
        with tui.shimmer("Testing cybernetic gradient shimmer wave..."):
            time.sleep(2.0)
    elif args.command == "themes":
        list_themes()
    elif args.command == "table":
        run_table_demo()
    elif args.command == "metrics":
        run_metrics_demo()
    elif args.command == "benchmark":
        run_benchmark()


if __name__ == "__main__":
    main()
