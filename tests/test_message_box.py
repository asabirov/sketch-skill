import base64
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).parents[1]
BOX = ROOT / "patterns" / "communication" / "message-box"


class MessageBoxTest(unittest.TestCase):
    def setUp(self):
        self.sketch = (BOX / "sketch.html").read_text(encoding="utf-8")
        self.record = (BOX / "pattern.md").read_text(encoding="utf-8")

    def test_record_lists_each_sketch_state(self):
        drawn = set(re.findall(r'<section data-state="([a-z-]+)"', self.sketch))
        listed = set(re.findall(r"^- `([a-z-]+)`:", self.record, re.MULTILINE))
        self.assertTrue({"file-attached", "image-attached", "mixed-attached", "long-name"} <= drawn)
        self.assertEqual(drawn, listed)

    def test_tiles_have_a_corner_remove_button(self):
        self.assertIn("remove.className = 'attachment-remove';", self.sketch)
        self.assertRegex(self.sketch, r"\.attachment-remove \{ position: absolute; top: -8px; right: -8px;")
        self.assertIn(".attachment-remove:focus-visible { outline:", self.sketch)
        self.assertNotIn("attachment-picture", self.sketch)

    def test_image_tile_shows_an_embedded_photo(self):
        # The owner chose a real photo in place of the image icon in rev_32efe038a783/d1.
        rule = re.search(r"\[data-sketch\] \.attachment-image \{([^}]*)\}", self.sketch).group(1)
        self.assertIn("cover", rule)
        photo = base64.b64decode(re.search(r'url\("data:image/jpeg;base64,([A-Za-z0-9+/=]+)"\)', rule).group(1))
        self.assertTrue(photo.startswith(b"\xff\xd8"))
        self.assertLessEqual(len(photo), 25_000)
        self.assertNotIn('data-tile-icon="image"', self.sketch)
        self.assertIn("if (file.kind !== 'image') tile.append(tile_icon(file.kind));", self.sketch)
        self.assertIn("CC0", self.record)

    def test_short_name_keeps_the_full_name(self):
        self.assertIn("name.length > 12 ? `...${name.slice(-9)}` : name", self.sketch)
        self.assertIn("label.setAttribute('aria-hidden', 'true');", self.sketch)
        self.assertIn("full.className = 'attachment-full';", self.sketch)
        self.assertIn("tile.title = file.name;", self.sketch)

    def test_labels_stay_inside_their_tiles(self):
        # A text tile is as wide as a file tile, so "Pasted text" fits.
        self.assertIn("[data-sketch] .attachment-file, [data-sketch] .attachment-text { width: 88px; }", self.sketch)
        # A long label clips at its start, so the end of the name and the extension stay.
        rule = re.search(r"\[data-sketch\] \.attachment-name \{([^}]*)\}", self.sketch).group(1)
        for declaration in ("max-width: 100%", "overflow: hidden", "text-overflow: ellipsis", "direction: rtl"):
            self.assertIn(declaration, rule)
        self.assertIn("text.dir = 'ltr';", self.sketch)

    def test_send_reason_is_for_assistive_technology_only(self):
        # The owner removed the visible reason in rev_236f12d9bd90/d1. Send still names it.
        rules = re.findall(r"^(\[data-sketch\][^{]*\.send-reason\b[^{]*)\{([^}]*)\}", self.sketch, re.MULTILINE)
        self.assertEqual(len(rules), 1)
        self.assertIn("clip-path: inset(50%)", rules[0][1])
        self.assertIn("const reasons = [upload_note, send_reason].filter(reason => !reason.hidden)", self.sketch)
        self.assertNotIn("Beside Send", self.record)

    def test_failed_send_keeps_the_tiles(self):
        self.assertIn("if (['mixed-attached', 'sending', 'send-error'].includes(state)) attachments =", self.sketch)


    def test_only_cmd_or_ctrl_enter_sends(self):
        self.assertIn("event.key === 'Enter' && (event.metaKey || event.ctrlKey)) { event.preventDefault(); start_send(); }", self.sketch)
        self.assertNotIn("!event.shiftKey", self.sketch)
        self.assertIn("if (event.isComposing) return;", self.sketch)
        self.assertIn("'⌘↵' : 'Ctrl+Enter'", self.sketch)
        self.assertIn("Enter never sends.", self.record)
        self.assertNotIn("Enter sends", self.record)


if __name__ == "__main__":
    unittest.main()
