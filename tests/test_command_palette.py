"""Static checks of the command-palette sketch.

The palette uses the kit's named motions for its entry, exit, list height and
mark selection. It defines no transition of its own for those changes.
"""
import pathlib
import unittest

ROOT = pathlib.Path(__file__).parents[1]
SKETCH = ROOT / "patterns" / "navigation" / "command-palette" / "sketch.html"


class CommandPaletteMotionTests(unittest.TestCase):
    def test_the_palette_uses_the_kit_motions(self):
        html = SKETCH.read_text(encoding="utf-8")
        self.assertIn("sketch.motion(palette, 'open')", html)
        self.assertIn("sketch.motion(palette, 'close')", html)
        self.assertNotIn("cmd_from", html)
        self.assertNotIn("cmd_enter", html)
        self.assertNotIn("cmd_leave", html)
        self.assertIn(
            "transition: height var(--sketch-motion-layout-duration) var(--sketch-motion-layout-easing)",
            html,
        )
        self.assertIn(
            "transition: transform var(--sketch-motion-layout-duration) var(--sketch-motion-layout-easing)",
            html,
        )


if __name__ == "__main__":
    unittest.main()
