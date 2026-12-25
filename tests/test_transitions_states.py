import json
import pathlib
import re
import unittest


ROOT = pathlib.Path(__file__).parents[1]
PATTERNS = ROOT / "patterns"


class TransitionsStatesTests(unittest.TestCase):
    """Each label of a transitions.json file must name a state of its sketch.

    The sketch shows a state with data-state="<label>". A label that names no
    state means that the sketch lost a variation, or that a variation keeps a
    label that the restructure did not draw.
    """

    def test_every_transition_label_names_a_sketch_state(self):
        missing = []
        for transitions in sorted(PATTERNS.glob("*/*/transitions.json")):
            pattern = transitions.parent
            labels = {record["label"] for record in json.loads(transitions.read_text(encoding="utf-8"))}
            if not labels:
                continue
            sketch_files = sorted(pattern.glob("sketch*.html"))
            self.assertTrue(sketch_files, f"{pattern.relative_to(ROOT)} has no sketch.html")
            states = set()
            for sketch in sketch_files:
                states |= set(re.findall(r'data-state="([^"]+)"', sketch.read_text(encoding="utf-8")))
            for label in sorted(labels - states):
                missing.append(f"{pattern.relative_to(PATTERNS)}: {label}")
        self.assertEqual(missing, [])

    def test_every_transition_entry_has_a_measurement(self):
        missing = []
        for transitions in sorted(PATTERNS.glob("*/*/transitions.json")):
            pattern = transitions.parent
            for index, record in enumerate(json.loads(transitions.read_text(encoding="utf-8"))):
                value = record.get("measurement")
                if value not in ("measured", "estimated"):
                    missing.append(f"{pattern.relative_to(PATTERNS)}[{index}]: {record.get('label')}")
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
