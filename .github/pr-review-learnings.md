# Review corrections

## Audit-log day strip, 17 December 2026

[The design review of PR 132](https://github.com/asabirov/sketch-skill/pull/132#issuecomment-7798276366) found six problems.

- `patterns/settings/audit-log/sketch.html` now dates sample rows relative to today and groups them by month.
- `assets/sketch.js` brings preset selections into view and hides the painted clear icon when all days are shown.
- `assets/sketch.css` keeps month labels visible while their days scroll.
- The audit filter row hides its scrollbars.
- A finger drag scrolls the shared strip. A 400 ms hold followed by a drag selects a range.
- `tests/test_kit_parts_browser.py` measures these states and checks native touch gestures.

Both pattern documents and the shared kit reference describe the corrected behavior.
