"""Comprehensive unit test suite for TUIHarness."""

import unittest
from tuiharness import (
    TUIHarness,
    Theme,
    THEMES,
    get_theme,
    Icons,
    SPINNERS,
    Spinner,
    Shimmer,
    DiffViewer,
    StepTree,
    StreamRenderer,
    StatusHUD,
    AudioHUD,
    hex_to_rgb,
    lerp_color,
    style,
    strip_ansi,
    visible_len,
    render_latex_to_unicode,
    format_math_block,
    format_inline_math,
)


class TestTUIHarness(unittest.TestCase):
    """Test suite covering all TUIHarness components and rendering primitives."""

    def setUp(self):
        self.tui = TUIHarness(theme="cyberpunk")

    def test_ansi_and_colors(self):
        rgb = hex_to_rgb("#38bdf8")
        self.assertEqual(rgb, (56, 189, 248))

        lerped = lerp_color("#000000", "#ffffff", 0.5)
        self.assertEqual(lerped, (127, 127, 127))

        styled = style("Hello", fg="#ff0000", bold=True)
        self.assertIn("Hello", styled)
        self.assertEqual(strip_ansi(styled), "Hello")
        self.assertEqual(visible_len(styled), 5)

    def test_themes(self):
        cp = get_theme("cyberpunk")
        self.assertEqual(cp.name, "cyberpunk")
        self.assertIn("dracula", THEMES)
        self.assertIn("matrix", THEMES)

        custom = Theme(name="custom_test", h1="#123456")
        self.assertEqual(custom.h1, "#123456")

    def test_spinners_catalog(self):
        self.assertGreaterEqual(len(SPINNERS), 20)
        self.assertIn("dots", SPINNERS)
        self.assertIn("quantum", SPINNERS)
        self.assertIn("cyber_hex", SPINNERS)
        self.assertIn("equalizer", SPINNERS)

        # Lifecycle test
        s = Spinner(name_or_frames="dots", text="Test spinner", show_elapsed=False)
        s.start()
        s.update_text("Updated text")
        s.stop()

    def test_shimmer_lifecycle(self):
        shimmer = self.tui.shimmer("Testing shimmer wave", fps=30)
        shimmer.start()
        shimmer.update_text("Shimmer update")
        shimmer.stop()

    def test_katex_math_rendering(self):
        # Greek & superscripts
        raw_eq = r"\alpha^2 + \beta_1 = \sqrt{x}"
        rendered = render_latex_to_unicode(raw_eq)
        self.assertIn("α²", rendered)
        self.assertIn("β₁", rendered)
        self.assertIn("√(x)", rendered)

        # Block math
        block = self.tui.math(r"\sum_{i=1}^N \theta_i", block=True)
        self.assertIn("∑", block)

        # Inline math
        inline = self.tui.math(r"\lambda \cdot \|\theta\|", block=False)
        self.assertIn("λ", inline)

    def test_markdown_rendering(self):
        md_text = """
# Heading One
## Heading Two
- Bullet Item 1
- Bullet Item 2
1. Ordered Item
`inline_code`
**bold text**
*italic text*
> [!NOTE] This is a note
| Col A | Col B |
| Data 1 | Data 2 |
"""
        output = self.tui.markdown(md_text)
        self.assertIn("Heading One", output)
        self.assertIn("Bullet Item 1", output)
        self.assertIn("NOTE", output)
        self.assertIn("Col A", output)

    def test_step_tree(self):
        tree = self.tui.tree("Agent Workflow Task")
        exp = tree.add("Explorer Phase", status="done", elapsed="30ms", role="explorer")
        exp.add_child("Read main.py", status="done")
        imp = tree.add("Implementer Phase", status="working", role="implementer")

        rendered = tree.render()
        self.assertIn("Agent Workflow Task", rendered)
        self.assertIn("Explorer Phase", rendered)
        self.assertIn("Read main.py", rendered)

    def test_diff_viewer(self):
        old_code = "line 1\nline 2\nline 3"
        new_code = "line 1\nline 2 modified\nline 3\nline 4"
        diff_str = self.tui.diff("example.py", old_code, new_code)

        self.assertIn("example.py", diff_str)
        self.assertIn("+2", diff_str)
        self.assertIn("-1", diff_str)
        self.assertIn("line 2 modified", diff_str)

    def test_stream_renderer(self):
        tokens = ["This ", "is ", "a ", "stream ", "test."]
        received = []
        for chunk in self.tui.stream(tokens, show_stats=False):
            received.append(chunk)

        self.assertEqual(received, tokens)

    def test_status_and_audio_hud(self):
        bar = self.tui.hud(steps="5/20", cost="$0.03", memory="18 MB", circuit="NORMAL", grounded="99.9%")
        clean_bar = strip_ansi(bar)
        self.assertIn("CIRCUIT: NORMAL", clean_bar)
        self.assertIn("Steps: 5/20", clean_bar)

        wave = self.tui.waveform([0.1, 0.5, 0.9, 0.3], width=10, title="Audio Test")
        self.assertIn("Audio Test", strip_ansi(wave))


if __name__ == "__main__":
    unittest.main()
