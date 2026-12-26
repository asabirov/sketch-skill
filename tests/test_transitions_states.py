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


INLINE_SCRIPT = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>")

FIELD = re.compile(
    r"\b(?P<key>label|trigger|element|property|animation|duration|delay|easing|measurement|easing_measurement)\s*:\s*(?P<val>null|true|false|-?\d+\.?\d*|'[^']*'|\"[^\"]*\")"
)

MOTION_FIELDS = ("duration", "delay", "easing", "measurement")


def _parse_literal(obj_text):
    out = {}
    for match in FIELD.finditer(obj_text):
        key = match.group("key")
        val = match.group("val")
        if val == "null":
            out[key] = None
        elif val == "true":
            out[key] = True
        elif val == "false":
            out[key] = False
        elif val.startswith("'") or val.startswith('"'):
            out[key] = val[1:-1]
        else:
            out[key] = float(val) if "." in val else int(val)
    return out


def _const_objects(scripts):
    consts = {}
    for src in scripts:
        for match in re.finditer(r"\b(?:const|let|var)\s+(\w+)\s*=\s*(\{[^{}]*\})\s*;", src):
            name, obj = match.group(1), match.group(2)
            if "duration" in obj or "easing" in obj or "animation" in obj:
                consts[name] = _parse_literal(obj)
    return consts


def _shorthand_keys(obj_text):
    cleaned = re.sub(r"\.\.\.\w+", "", obj_text)
    return re.findall(r"(?<![\w$])([A-Za-z_$][\w$]*)\s*(?=,|})", cleaned)


def _parse_with_spread(obj_text, consts):
    out = {}
    for spread in re.findall(r"\.\.\.(\w+)", obj_text):
        if spread in consts:
            out.update(consts[spread])
    out.update(_parse_literal(obj_text))
    return out


def _parse_array(expr, consts, scripts):
    expr = expr.strip()
    if expr == "[]":
        return []
    if re.fullmatch(r"\w+", expr):
        for src in scripts:
            match = re.search(r"\b(?:const|let|var)\s+" + expr + r"\s*=\s*([^;]+);", src)
            if match:
                return _parse_array(match.group(1).strip(), consts, scripts)
        return None
    if expr.startswith("[") and expr.endswith("]"):
        return [_parse_with_spread(obj, consts) for obj in re.findall(r"\{[^{}]*\}", expr[1:-1])]
    match = re.match(r"\[([^\]]+)\]\.map\(\s*(\w+)\s*=>\s*\((\{[^{}]*\})\)\s*\)", expr)
    if match:
        labels = [a or b for a, b in re.findall(r"'([^']*)'|\"([^\"]*)\"", match.group(1))]
        param = match.group(2)
        template = match.group(3)
        records = []
        for label in labels:
            record = _parse_with_spread(template, consts)
            if param in _shorthand_keys(template):
                record[param] = label
            records.append(record)
        return records
    return None


def embedded_records(html):
    """Return the motion records that a sketch embeds, or None if it embeds none."""
    if not re.search(r"__sketchTransitions|transition_records", html):
        return None
    scripts = INLINE_SCRIPT.findall(html)
    consts = _const_objects(scripts)
    expression = None
    for src in scripts:
        match = re.search(r"window\.__sketchTransitions\s*=\s*([^;]+);", src)
        if match:
            expression = match.group(1).strip()
            break
    if expression is None:
        for src in scripts:
            match = re.search(r"\b(?:const|let|var)\s+transition_records\s*=\s*([^;]+);", src)
            if match:
                expression = match.group(1).strip()
                break
    if expression is None:
        return None
    return _parse_array(expression, consts, scripts)


class TransitionsEmbeddedRecordsTests(unittest.TestCase):
    """Each embedded motion record must match its transitions.json record.

    A sketch embeds its record with window.__sketchTransitions so the viewer
    can show it. When transitions.json changes and the embedded record does
    not, the sketch plays the old value.
    """

    def test_each_embedded_record_matches_transitions_json(self):
        mismatches = []
        for transitions in sorted(PATTERNS.glob("*/*/transitions.json")):
            expected = json.loads(transitions.read_text(encoding="utf-8"))
            for sketch in sorted(transitions.parent.glob("sketch*.html")):
                records = embedded_records(sketch.read_text(encoding="utf-8"))
                if not records:
                    continue
                for embedded in records:
                    match = next(
                        (
                            record
                            for record in expected
                            if record.get("label") == embedded.get("label")
                            and record.get("element") == embedded.get("element")
                            and record.get("property") == embedded.get("property")
                            and record.get("animation") == embedded.get("animation")
                        ),
                        None,
                    )
                    if match is None:
                        mismatches.append(
                            f"{sketch.relative_to(PATTERNS)}: embedded record has no transitions.json record: {json.dumps(embedded)}"
                        )
                        continue
                    for field in MOTION_FIELDS:
                        if embedded.get(field) != match.get(field):
                            mismatches.append(
                                f"{sketch.relative_to(PATTERNS)}: {embedded.get('label')} {field} "
                                f"{json.dumps(embedded.get(field))} != {json.dumps(match.get(field))}"
                            )
        self.assertEqual(mismatches, [])


if __name__ == "__main__":
    unittest.main()
