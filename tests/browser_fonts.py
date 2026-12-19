# Why: each record file sits three folders below the root, so one relative address reaches assets/ from every record.
FONT_URL = "../../../assets/fonts/Geist-Variable.woff2"

GEIST_FONT_FACE = """
new MutationObserver((records, watch) => {
  const head = document.head || document.documentElement;
  if (!head) return;
  watch.disconnect();
  const style = document.createElement('style');
  style.textContent = '@font-face { font-family: Geist; src: url("__FONT_URL__") format("woff2"); font-weight: 100 900; font-style: normal; font-display: block; }';
  head.appendChild(style);
  document.fonts.load('14px Geist');
}).observe(document, { childList: true, subtree: true });
""".replace("__FONT_URL__", FONT_URL)


def wait_for_geist(page):
    page.evaluate("() => document.fonts.load('14px Geist').then(() => document.fonts.ready)")
