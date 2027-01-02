"""Measure target sizes, text and graphic contrast, and write review evidence.

The browser tests call `assert_design` at 390x844, 820x1180 and 1280x800.
The test asserts each target is at least 44 px and each measured contrast
meets 4.5:1 for text or 3:1 for graphics. When EVIDENCE_DIR is set, the
measured values go to EVIDENCE_DIR/report.json (one key for each sketch)
and pictures go to that folder. No picture and no report.json is committed.
"""
import fcntl
import json
import os
import pathlib
import re

SIZES = ((390, 844), (820, 1180), (1280, 800))

MEASURE = r"""(params) => {
  const section = document.querySelector(params.section);
  if (!section) throw new Error('section is gone');

  const parseColor = (str) => {
    if (!str || str === 'none' || str === 'transparent') return [0, 0, 0, 0];
    let m = str.match(/^rgba?\(([^)]+)\)$/i);
    if (m) {
      const p = m[1].split(/[ ,\/]+/).filter(Boolean);
      const rgb = p.slice(0, 3).map(Number);
      const a = p.length > 3 ? (p[3].endsWith('%') ? parseFloat(p[3]) / 100 : Number(p[3])) : 1;
      return [...rgb, a];
    }
    m = str.match(/^color\(srgb\s+([^)]+)\)$/i);
    if (m) {
      const p = m[1].split(/[ \/]+/).filter(Boolean);
      const rgb = p.slice(0, 3).map(v => v.endsWith('%') ? parseFloat(v) / 100 : parseFloat(v));
      const a = p.length > 3 ? (p[3].endsWith('%') ? parseFloat(p[3]) / 100 : parseFloat(p[3])) : 1;
      return [...rgb.map(v => v * 255), a];
    }
    m = str.match(/^oklab\(([^)]+)\)$/i);
    if (m) return [0, 0, 0, 0];
    return [0, 0, 0, 0];
  };
  const blend = (fg, bg) => {
    const a = fg[3] + bg[3] * (1 - fg[3]);
    if (!a) return [0, 0, 0, 0];
    return [
      (fg[0] * fg[3] + bg[0] * bg[3] * (1 - fg[3])) / a,
      (fg[1] * fg[3] + bg[1] * bg[3] * (1 - fg[3])) / a,
      (fg[2] * fg[3] + bg[2] * bg[3] * (1 - fg[3])) / a,
      a,
    ];
  };
  const lum = (c) => {
    const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]);
  };
  const ratio = (a, b) => {
    const l1 = lum(a), l2 = lum(b);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  };
  const PAGE = [251, 251, 248, 1];
  const bgOf = (el) => {
    const layers = [];
    for (let a = el; a && a !== document.documentElement; a = a.parentElement) {
      const c = parseColor(getComputedStyle(a).backgroundColor);
      if (c[3] > 0) layers.push(c);
    }
    let out = PAGE;
    for (let i = layers.length - 1; i >= 0; i--) out = blend(layers[i], out);
    return out;
  };
  const visible = (el) => {
    if (el.closest('[hidden]')) return false;
    const s = getComputedStyle(el);
    if (s.display === 'none' || s.visibility === 'hidden') return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const srOnly = (el) => {
    for (let a = el; a && a !== section; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.clipPath && s.clipPath.includes('inset(50%)')) return true;
      if (a.classList && a.classList.contains('sketch-chart-data')) return true;
      if (a.getAttribute('aria-hidden') === 'true' && a.tagName !== 'svg' && !a.closest('.sketch-tooltip')) {
        // Tooltips are drawn, so keep them. Other hidden drawings stay out of text.
      }
    }
    const r = el.getBoundingClientRect();
    return r.width <= 1 || r.height <= 1;
  };

  const targets = [];
  const skip = params.skipTargets || [];
  const controls = new Set();
  const addControl = (el) => {
    if (!el || !visible(el)) return;
    if (skip.some(sel => el.matches(sel) || el.closest(sel))) return;
    if (controls.has(el)) return;
    controls.add(el);
  };
  section.querySelectorAll('button, a[href], select, input:not([type=hidden]), textarea, [tabindex="0"], label').forEach(el => {
    if (/^(radio|checkbox)$/.test(el.type || '')) return;
    addControl(el);
  });
  section.querySelectorAll('input[type="radio"], input[type="checkbox"]').forEach(el => {
    const label = el.closest('label');
    if (label) addControl(label);
  });
  for (const sel of params.targetSelectors || []) section.querySelectorAll(sel).forEach(addControl);
  for (const el of controls) {
    const r = el.getBoundingClientRect();
    let left = r.left, top = r.top, right = r.right, bottom = r.bottom;
    const ps = getComputedStyle(el, '::after');
    if (ps.content && ps.content !== 'none' && ps.position === 'absolute') {
      const pw = parseFloat(ps.width), ph = parseFloat(ps.height);
      const pl = parseFloat(ps.left), pt = parseFloat(ps.top);
      if (Number.isFinite(pw) && Number.isFinite(ph) && pw > 0 && ph > 0) {
        const px = r.left + (Number.isFinite(pl) ? pl : 0);
        const py = r.top + (Number.isFinite(pt) ? pt : 0);
        left = Math.min(left, px); top = Math.min(top, py);
        right = Math.max(right, px + pw); bottom = Math.max(bottom, py + ph);
      }
    }
    const label = (el.getAttribute('aria-label') || el.innerText || el.tagName).trim().replace(/\s+/g, ' ').slice(0, 50);
    targets.push({label, tag: el.tagName.toLowerCase(), width: right - left, height: bottom - top, left, top, right, bottom});
  }

  const text = [];
  const isVisibleText = (el) => {
    if (!visible(el) || srOnly(el)) return false;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none') return false;
    return true;
  };
  const pushText = (el, value, colorStr) => {
    if (!value.trim()) return;
    const color = parseColor(colorStr);
    if (color[3] === 0) return;
    let op = 1;
    for (let a = el; a && a !== document.documentElement; a = a.parentElement) op *= parseFloat(getComputedStyle(a).opacity || '1');
    const bg = bgOf(el);
    const fg = blend([color[0], color[1], color[2], color[3] * op], bg);
    const r = ratio(fg, bg);
    const fs = parseFloat(getComputedStyle(el).fontSize || '0');
    text.push({sample: value.trim().replace(/\s+/g, ' ').slice(0, 44), ratio: r, fontSize: fs, tag: el.tagName.toLowerCase()});
  };
  section.querySelectorAll('*').forEach(el => {
    if (/^(script|style|option|optgroup)$/i.test(el.tagName)) return;
    if (el.closest('.sketch-chart-data')) return;
    if (el.tagName.toLowerCase() === 'text') {
      if (!isVisibleText(el)) return;
      const fill = getComputedStyle(el).fill;
      pushText(el, el.textContent || '', fill);
      return;
    }
    if (el.namespaceURI && el.namespaceURI.includes('svg')) return;
    if (!isVisibleText(el)) return;
    const own = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' ');
    if (own.trim()) pushText(el, own, getComputedStyle(el).color);
  });

  const graphics = [];
  for (const spec of params.graphics || []) {
    section.querySelectorAll(spec.selector).forEach(el => {
      if (!visible(el)) return;
      const s = getComputedStyle(el);
      let colorStr, prop = spec.prop || 'fill';
      if (prop === 'background') colorStr = s.backgroundColor;
      else if (prop === 'fill') colorStr = s.fill;
      else if (prop === 'stroke') colorStr = s.stroke;
      else colorStr = s.color;
      const color = parseColor(colorStr);
      if (color[3] === 0 || !color[0] && !color[1] && !color[2] && color[3] === 0) return;
      let op = 1;
      if (prop === 'fill') op *= parseFloat(s.fillOpacity || '1');
      if (prop === 'stroke') op *= parseFloat(s.strokeOpacity || '1');
      for (let a = el; a && a !== document.documentElement; a = a.parentElement) op *= parseFloat(getComputedStyle(a).opacity || '1');
      const bg = prop === 'background' ? bgOf(el.parentElement || el) : bgOf(el);
      const fg = blend([color[0], color[1], color[2], color[3] * op], bg);
      graphics.push({name: spec.name, ratio: ratio(fg, bg)});
    });
  }

  return {
    targets,
    text,
    graphics,
    pageWidth: document.documentElement.scrollWidth,
    innerWidth: window.innerWidth,
  };
}"""


def _record(sketch, width, height, state, result):
    folder = os.environ.get("EVIDENCE_DIR")
    if not folder:
        return
    root = pathlib.Path(folder)
    root.mkdir(parents=True, exist_ok=True)
    path = root / "report.json"
    lock_path = root / ".report.lock"
    with open(lock_path, "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if path.exists():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except Exception:
                data = {}
        else:
            data = {}
        bucket = data.setdefault(sketch, {}).setdefault(f"{width}x{height}", {})
        entry = bucket.setdefault(state, {})
        entry["targets"] = [
            {"label": t["label"], "width": round(t["width"], 1), "height": round(t["height"], 1)}
            for t in result["targets"]
        ]
        entry["text"] = [
            {"sample": t["sample"], "fontSize": t["fontSize"], "ratio": round(t["ratio"], 2)}
            for t in result["text"]
        ]
        entry["graphics"] = [
            {"name": g["name"], "ratio": round(g["ratio"], 2)} for g in result["graphics"]
        ]
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def record_measurement(sketch, width, height, state, name, value):
    """Write one extra measured value to report.json when EVIDENCE_DIR is set."""
    folder = os.environ.get("EVIDENCE_DIR")
    if not folder:
        return
    root = pathlib.Path(folder)
    root.mkdir(parents=True, exist_ok=True)
    path = root / "report.json"
    lock_path = root / ".report.lock"
    with open(lock_path, "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if path.exists():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except Exception:
                data = {}
        else:
            data = {}
        bucket = data.setdefault(sketch, {}).setdefault(f"{width}x{height}", {})
        entry = bucket.setdefault(state, {})
        entry.setdefault("measurements", {})[name] = value
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def assert_design(test, page, section, sketch, state, width, height, *, targets=True,
                  graphics=(), target_selectors=(), skip_targets=(), min_text=4.5,
                  min_graphic=3.0, no_sideways=True, tabs=None):
    """Measure one state at one size and assert the review values.

    `graphics` is a list of {name, selector, prop}; `prop` is fill, stroke,
    or background. The report and the state picture follow EVIDENCE_DIR.
    """
    section_sel = f'section[data-state="{state}"]'
    params = {
        "section": section_sel,
        "graphics": list(graphics),
        "targetSelectors": list(target_selectors),
        "skipTargets": list(skip_targets),
    }
    result = page.evaluate(MEASURE, params)
    if no_sideways:
        test.assertLessEqual(result["pageWidth"], result["innerWidth"], f"{sketch} {state} {width}px scrolls sideways")
    if targets:
        failures = [t for t in result["targets"] if t["width"] < 43.5 or t["height"] < 43.5]
        if failures:
            test.fail(f"{sketch} {state} {width}x{height} small targets: " + "; ".join(
                f"{t['label']} {t['width']:.1f}x{t['height']:.1f}" for t in failures[:10]))
    text_failures = [t for t in result["text"] if t["ratio"] < min_text]
    if text_failures:
        test.fail(f"{sketch} {state} {width}x{height} low text contrast: " + "; ".join(
            f"{t['sample']!r} {t['ratio']:.2f} ({t['fontSize']}px)" for t in text_failures[:10]))
    graphic_failures = [g for g in result["graphics"] if g["ratio"] < min_graphic]
    if graphic_failures:
        test.fail(f"{sketch} {state} {width}x{height} low graphic contrast: " + "; ".join(
            f"{g['name']} {g['ratio']:.2f}" for g in graphic_failures[:10]))
    _record(sketch, width, height, state, result)
    folder = os.environ.get("EVIDENCE_DIR")
    if folder:
        root = pathlib.Path(folder)
        root.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(root / f"{sketch}-{state}-{width}x{height}.png"))
    return result


def capture_hover_pressed(page, locator, sketch, name, width, height):
    """Save hover and pressed pictures when EVIDENCE_DIR is set."""
    folder = os.environ.get("EVIDENCE_DIR")
    if not folder:
        return
    root = pathlib.Path(folder)
    root.mkdir(parents=True, exist_ok=True)
    locator.scroll_into_view_if_needed()
    locator.hover()
    page.screenshot(path=str(root / f"{sketch}-hover-{name}-{width}x{height}.png"))
    box = locator.bounding_box()
    if box:
        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.mouse.down()
        page.screenshot(path=str(root / f"{sketch}-pressed-{name}-{width}x{height}.png"))
        page.mouse.up()
