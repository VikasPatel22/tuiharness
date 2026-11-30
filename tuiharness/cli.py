"""Developer CLI interface for TUIHarness.

Usage:
    tuiharness demo
    tuiharness spinners
    tuiharness shimmer
    tuiharness themes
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
        time.sleep(2.0)
    print()

    # 2. Curated Spinners
    print(style("2. Spinners Showcase:", fg=tui.theme.h2, bold=True))
    with tui.spinner("dots", "Explorer scanning file tree..."):
        time.sleep(1.0)
    with tui.spinner("quantum", "Compiling AST mutation graph..."):
        time.sleep(1.0)
    with tui.spinner("cyber_hex", "LoopCircuit monitoring tool cycle..."):
        time.sleep(1.0)
    print()

    # 3. Reactive Step Execution Tree
    print(style("3. Reactive Agent Triad Execution Tree:", fg=tui.theme.h2, bold=True))
    tree = tui.tree("Refactoring Engine Microservice")
    exp = tree.add("Scan Repository Files", status="done", elapsed="42ms", role="explorer")
    exp.add_child("main.py (Read AST)", status="done", elapsed="12ms")
    exp.add_child("config.json (Read settings)", status="done", elapsed="8ms")
    imp = tree.add("Apply Surgical Diffs", status="working", detail="Writing target changes...", role="implementer")
    imp.add_child("Target: port = 8080 -> 9000", status="done", elapsed="15ms")
    ver = tree.add("Verify Zero Hallucinations", status="pending", role="verifier")
    print(tree.render())
    print()

    # 4. Surgical Diff Viewer
    print(style("4. Surgical Diff Viewer:", fg=tui.theme.h2, bold=True))
    old_code = "def start_server():\n    host = '127.0.0.1'\n    port = 8080\n    return host, port"
    new_code = "def start_server():\n    host = '0.0.0.0'\n    port = 9000\n    # Security hardened\n    return host, port"
    print(tui.diff("server/main.py", old_code, new_code))
    print()

    # 5. Markdown with KaTeX Math Formulation
    print(style("5. GitHub Markdown with Embedded KaTeX Math:", fg=tui.theme.h2, bold=True))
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

    # 6. Status HUD and Audio Waveform
    print(style("6. Cybernetic Status HUD & Audio Waveform:", fg=tui.theme.h2, bold=True))
    print(tui.hud(steps="4/25", cost="$0.02", memory="14.2 MB", circuit="NORMAL", grounded="99.8%"))
    print()
    amplitudes = [0.1, 0.3, 0.6, 0.9, 1.0, 0.8, 0.5, 0.2, 0.4, 0.7, 0.95, 0.6, 0.3, 0.1]
    print(f"  {tui.waveform(amplitudes, title='EdgeMind-Voice Output Stream')}")
    print()
    print(style("✔ Demo Completed Successfully!", fg=tui.theme.success, bold=True))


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
    parser.add_argument("command", nargs="?", default="demo", choices=["demo", "spinners", "shimmer", "themes", "benchmark"])
    args = parser.parse_args()

    if args.command == "demo":
        run_demo()
    elif args.command == "spinners":
        list_spinners()
    elif args.command == "shimmer":
        tui = TUIHarness()
        with tui.shimmer("Testing cybernetic gradient shimmer wave..."):
            time.sleep(3.0)
    elif args.command == "themes":
        list_themes()
    elif args.command == "benchmark":
        run_benchmark()


if __name__ == "__main__":
    main()
