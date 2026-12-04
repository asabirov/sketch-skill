import json
import pathlib
import shutil
import subprocess
import unittest


ROOT = pathlib.Path(__file__).parents[1]
PICKER = ROOT / "patterns" / "data" / "date-range-picker"
FILES = ("sketch.html", "sketch-days.html", "sketch-day-strip.html", "sketch-two-years.html")

# Run the inline script of a sketch in Node, with only the two globals that
# the top level reads: matchMedia and document.querySelectorAll. The empty
# querySelectorAll result means start_picker and start_strip never run, so the
# units object stays reachable and its typed function can be called.
HARNESS = r"""
const fs = require("fs");
const vm = require("vm");
const html = fs.readFileSync(process.argv[1], "utf8");
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const context = {
  matchMedia: () => ({ matches: false, addEventListener: () => {} }),
  document: { querySelectorAll: () => [] },
};
context.globalThis = context;
vm.createContext(context);
vm.runInContext(script, context, { filename: "sketch.js" });
const result = vm.runInContext(`({invalidApr: units.day.typed("31 Apr 2026"), invalidFeb: units.day.typed("29 Feb 2026"), validSep: units.day.typed("30 Sep 2026"), validLeap: units.day.typed("29 Feb 2024")})`, context);
process.stdout.write(JSON.stringify(result));
"""


class DateRangePickerTypedDateTest(unittest.TestCase):
    """An impossible typed day keeps the old value, in each sketch file.

    Date.UTC moves 31 Apr 2026 into 1 May 2026, and 29 Feb 2026 into 1 Mar 2026.
    The typed function must refuse such a date instead of accepting the moved day.
    """

    def test_impossible_typed_days_are_refused(self):
        if shutil.which("node") is None:
            self.skipTest("node is not installed")
        for name in FILES:
            with self.subTest(file=name):
                run = subprocess.run(
                    ["node", "-e", HARNESS, str(PICKER / name)],
                    capture_output=True,
                    text=True,
                )
                if run.returncode != 0:
                    self.fail(f"node harness failed for {name}: {run.stderr}")
                typed = json.loads(run.stdout)
                self.assertIsNone(typed["invalidApr"], "31 Apr 2026 was accepted")
                self.assertIsNone(typed["invalidFeb"], "29 Feb 2026 was accepted")
                self.assertIsNotNone(typed["validSep"], "30 Sep 2026 was refused")
                self.assertIsNotNone(typed["validLeap"], "29 Feb 2024 was refused")


if __name__ == "__main__":
    unittest.main()
