# TUIHarness

> High-performance Terminal User Interface, Shimmer Wave & Cybernetic Cockpit for Autonomous AI Agents.

[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Latency](https://img.shields.io/badge/Render%20Latency-<0.08ms-emerald?style=flat-square)](https://github.com/VikasPatel22/tuiharness)
[![Spinners](https://img.shields.io/badge/Spinners-20+-purple?style=flat-square)](https://github.com/VikasPatel22/tuiharness)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-orange?style=flat-square)](https://github.com/VikasPatel22/tuiharness)

---

## Highlights

- **✨ 24-Bit TrueColor Shimmer Waves**: Animated gradient wave sweeping smoothly across text at 30–60 FPS to represent model reasoning without screen tearing.
- **🌀 20+ Spinner Catalog**: From classic Braille dots to quantum blocks, cyber hexagons, lunar orbits, radar sweeps, and audio equalizers.
- **📐 KaTeX / LaTeX to Unicode Engine**: Converts complex mathematical formulas into crisp Unicode equations in the terminal (`x² + y²`, `∑`, `∫`, `√(x)`, `α`, `β`, `θ`, `∈`, `ℝ`).
- **🎨 100% Developer-Customizable Themes**: Choose exact Hex or TrueColor palettes for headings (`H1`, `H2`, `H3`), bullet points, math equations, code blocks, and box borders.
- **⚡ Parallel AI Token Streaming**: Real-time typing animation with a pulsing cybernetic cursor (`▌`), on-the-fly syntax parsing, and concurrent background performance counters.
- **🌳 Reactive Agent Thought Tree**: Live hierarchical step execution tree tracking Explorer, Implementer, and Verifier triad phases with elapsed timestamps.
- **⇄ Surgical Diff Viewer**: High-contrast green/red unified diffs with line numbers, stats, and interactive approval review gates (`[y/n/a]`).
- **🔒 Zero External Dependencies**: 100% pure Python standard library. Runs natively on Windows 10/11 (with Virtual Terminal Sequences), macOS, and Linux.

---

## Quickstart

### Installation

```bash
pip install tuiharness
```

### Python SDK

```python
from tuiharness import TUIHarness, Theme

# 1. Initialize with a curated theme or custom color palette
tui = TUIHarness(theme="cyberpunk")

# 2. Shimmer wave thinking animation
with tui.shimmer("Synthesizing architectural reasoning trace..."):
    time.sleep(2.0)

# 3. Reactive agent execution tree
tree = tui.tree("Refactoring Payment Gateway")
exp = tree.add("Scan Codebase", status="done", elapsed="42ms", role="explorer")
exp.add_child("main.py (Read AST)", status="done")
imp = tree.add("Apply Surgical Mutation", status="working", role="implementer")
ver = tree.add("Verify Zero Hallucinations", status="pending", role="verifier")
print(tree.render())

# 4. Render Markdown with embedded LaTeX Math
tui.print_markdown("""
# Optimization Target
The acoustic loss objective is defined as:

$$ \\Delta F_0 = \\sum_{i=1}^N [ \\alpha_i \\cdot \\sqrt{\\theta_i} ] + \\lambda \\cdot \\|\\theta\\|^2 $$

- Parameter bound: $\\theta \\in \\mathbb{R}^d$
- Convergence threshold: $\\epsilon \\leq 10^{-4}$
""")

# 5. Interactive diff review gate
if tui.confirm_diff("main.py", old_code, new_code):
    apply_mutation()
```

### Developer CLI

```bash
# Full interactive demo showcase
tuiharness demo

# Preview all 20+ available spinners
tuiharness spinners

# Test shimmer wave gradient animation
tuiharness shimmer

# Run sub-millisecond latency benchmarks
tuiharness benchmark
```

---

## Empirical Benchmarks

Benchmarked locally on Python 3.11 with zero external runtime dependencies:

| Metric | P50 Latency | Throughput | Zero Dependency |
| :--- | :--- | :--- | :---: |
| **LaTeX Math Parse** | **0.052 ms** / formula | 19,200+ ops/sec | Pure Python |
| **Markdown Render** | **0.059 ms** / doc | 16,900+ ops/sec | Pure Python |
| **Surgical Diff Render** | **0.074 ms** / diff | 13,500+ ops/sec | Pure Python |

---

## Contributing & Support

- Issues & Features: [GitHub Issues](https://github.com/VikasPatel22/tuiharness/issues)
- License: MIT
