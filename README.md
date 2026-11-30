# TUIHarness

> High-performance Terminal User Interface, Shimmer Wave & Cybernetic Cockpit for Autonomous AI Agents.

[![PyPI Version](https://img.shields.io/pypi/v/tuiharness.svg?style=flat-square&color=blue)](https://pypi.org/project/tuiharness/)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Latency](https://img.shields.io/badge/Render%20Latency-<0.1ms-emerald?style=flat-square)](https://github.com/VikasPatel22/tuiharness)
[![Spinners](https://img.shields.io/badge/Spinners-20+-purple?style=flat-square)](https://github.com/VikasPatel22/tuiharness)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-orange?style=flat-square)](https://github.com/VikasPatel22/tuiharness)

---

## Highlights

- **✨ 24-Bit TrueColor Shimmer Waves**: Animated gradient wave sweeping smoothly across text at 30–60 FPS to represent model reasoning without screen tearing.
- **🌀 20+ Spinner Catalog**: From classic Braille dots to quantum blocks, cyber hexagons, lunar orbits, radar sweeps, and audio equalizers.
- **⇄ Git Diff TUI & Surgical Inspector**:
  - Live Git repository diff inspection (`git diff`, `git diff --staged`) with `--stat` summaries.
  - Character/word-level intraline highlights showing exact modified tokens.
  - Side-by-side split view or unified high-contrast view.
  - Interactive approval gates (`[y/n/a]`) for autonomous agent safety.
- **🧠 Chain-of-Thought & Reasoning Blocks**: Cybernetic `<thinking>` frames with token count, elapsed reasoning time, and collapsible toggle.
- **📐 KaTeX / LaTeX to Unicode Engine**: Converts complex mathematical formulas into crisp Unicode equations in the terminal (`x² + y²`, `∑`, `∫`, `√(x)`, `α`, `β`, `θ`, `∈`, `ℝ`).
- **📊 Cybernetic Tables & Panels**: Auto-sizing tabular columns, left/center/right alignment, zebra striping, and border styles (`rounded`, `heavy`, `double`, `ascii`, `minimal`).
- **🤖 LLM Telemetry Cards**: High-density resource monitoring tracking Model, Latency, Prompt/Completion Tokens, TPS, Cost ($), and Cache hit rates.
- **🎯 Human-in-the-Loop Prompts**: Keyboard arrow navigation menu (`select`), multiselect checklists (`multiselect`), and confirmation prompts (`confirm`) with graceful non-interactive fallbacks.
- **🎨 100% Developer-Customizable Themes**: Choose exact Hex or TrueColor palettes for headings (`H1`, `H2`, `H3`), bullet points, math equations, code blocks, and box borders. Built-in themes: `cyberpunk`, `monokai_pro`, `dracula`, `nord`, `matrix`, `minimal`.
- **⚡ Parallel AI Token Streaming**: Real-time typing animation with a pulsing cybernetic cursor (`▌`), on-the-fly syntax parsing, and concurrent background performance counters.
- **🌳 Reactive Agent Thought Tree**: Live hierarchical step execution tree tracking Explorer, Implementer, and Verifier triad phases with elapsed timestamps.
- **🔒 Zero External Dependencies**: 100% pure Python standard library. Runs natively on Windows 10/11 (with Virtual Terminal Sequences), macOS, and Linux.

---

## Quickstart

### Installation

```bash
pip install tuiharness
```

### Python SDK

```python
import time
from tuiharness import TUIHarness

# 1. Initialize with a curated theme or custom color palette
tui = TUIHarness(theme="cyberpunk")

# 2. Shimmer wave thinking animation
with tui.shimmer("Synthesizing architectural reasoning trace..."):
    time.sleep(1.5)

# 3. Agent Reasoning & Chain-of-Thought (CoT)
print(tui.thinking(
    "Analyzing AST diff for boundary conditions...\nIdentified IndexError risk. Synthesizing clamp guard.",
    duration_s=1.24,
    token_count=186,
))

# 4. Reactive agent execution tree
tree = tui.tree("Refactoring Payment Gateway")
exp = tree.add("Scan Codebase", status="done", elapsed="42ms", role="explorer")
exp.add_child("main.py (Read AST)", status="done")
imp = tree.add("Apply Surgical Mutation", status="working", role="implementer")
ver = tree.add("Verify Zero Hallucinations", status="pending", role="verifier")
print(tree.render())

# 5. Git Diff TUI (Unified or Side-by-Side)
old_code = "def start_server(host='127.0.0.1', port=8080):\n    return run(host, port)"
new_code = "def start_server(host='0.0.0.0', port=9000, secure=True):\n    return run(host, port)"
print(tui.diff("server/main.py", old_code, new_code, side_by_side=True))

# 6. Cybernetic Tables & Telemetry Cards
tbl = tui.table(headers=["Agent Role", "Subsystem", "Status"], border_style="rounded")
tbl.add_row("Explorer", "AST Parser", "ONLINE")
tbl.add_row("Implementer", "Diff Engine", "BUSY")
print(tbl.render())

print(tui.metrics(
    model="claude-3-7-sonnet",
    latency_s=1.85,
    prompt_tokens=1420,
    completion_tokens=480,
    cost_usd=0.0114,
    cache_hit_rate=0.88,
))

# 7. Render Markdown with embedded LaTeX Math
tui.print_markdown("""
# Optimization Target
The acoustic loss objective is defined as:

$$ \\Delta F_0 = \\sum_{i=1}^N [ \\alpha_i \\cdot \\sqrt{\\theta_i} ] + \\lambda \\cdot \\|\\theta\\|^2 $$

- Parameter bound: $\\theta \\in \\mathbb{R}^d$
- Convergence threshold: $\\epsilon \\leq 10^{-4}$
""")
```

### Developer CLI

```bash
# Full interactive demo showcase
tuiharness demo

# Live Git Diff in terminal (with intraline highlights)
tuiharness diff
tuiharness diff --staged
tuiharness diff --side-by-side

# Preview all 20+ spinners
tuiharness spinners

# Preview cybernetic table borders
tuiharness table

# Preview LLM telemetry metrics
tuiharness metrics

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
| **LaTeX Math Parse** | **0.069 ms** / formula | 14,400+ ops/sec | Pure Python |
| **Markdown Render** | **0.075 ms** / doc | 13,300+ ops/sec | Pure Python |
| **Surgical Diff Render** | **0.135 ms** / diff | 7,400+ ops/sec | Pure Python |

---

## Contributing & Support

- Issues & Features: [GitHub Issues](https://github.com/VikasPatel22/tuiharness/issues)
- License: MIT
