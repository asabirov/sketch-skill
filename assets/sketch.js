/* Local-only presentation helper. Load after markup; no network requests. */
(() => {
  const page = document.querySelector('[data-sketch]');
  if (!page) return;
  const defs = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  defs.setAttribute('aria-hidden', 'true');
  defs.style.position = 'absolute';
  defs.style.width = '0';
  defs.style.height = '0';
  const rough = document.createElementNS('http://www.w3.org/2000/svg', 'filter');
  rough.setAttribute('id', 'sketch-rough');
  rough.setAttribute('x', '-20%');
  rough.setAttribute('y', '-20%');
  rough.setAttribute('width', '140%');
  rough.setAttribute('height', '140%');
  const noise = document.createElementNS('http://www.w3.org/2000/svg', 'feTurbulence');
  noise.setAttribute('type', 'fractalNoise');
  noise.setAttribute('baseFrequency', '0.04');
  noise.setAttribute('numOctaves', '2');
  noise.setAttribute('seed', '7');
  noise.setAttribute('result', 'noise');
  const displace = document.createElementNS('http://www.w3.org/2000/svg', 'feDisplacementMap');
  displace.setAttribute('in', 'SourceGraphic');
  displace.setAttribute('in2', 'noise');
  displace.setAttribute('scale', '3');
  displace.setAttribute('xChannelSelector', 'R');
  displace.setAttribute('yChannelSelector', 'G');
  rough.append(noise, displace);
  defs.append(rough);
  page.append(defs);
  // A page can set html[data-theme] and may change it at any time; the CSS reads it.
  // Until the page sets it, follow the system theme. Never overwrite a value the page set.
  const root = document.documentElement;
  const system = matchMedia('(prefers-color-scheme: dark)');
  /* A gallery opens a page with ?theme=dark or ?theme=light. That counts as a value the page set. */
  const asked = new URLSearchParams(location.search).get('theme');
  if (!root.hasAttribute('data-theme') && ['light', 'dark'].includes(asked)) root.dataset.theme = asked;
  let pageTheme = root.hasAttribute('data-theme');
  const watch = new MutationObserver(() => { pageTheme = true; watch.disconnect(); });
  if (!pageTheme) watch.observe(root, {attributeFilter: ['data-theme']});
  function applyTheme() {
    if (watch.takeRecords().length) { pageTheme = true; watch.disconnect(); }
    if (pageTheme) return;
    root.dataset.theme = system.matches ? 'dark' : 'light';
    watch.takeRecords();
  }
  system.addEventListener('change', applyTheme);
  /* Why: an older WebKit lets height: fit-content stretch a modal dialog to its insets, so the script places it by its top. */
  const placeDialog = dialog => {
    if (!dialog.open) {
      if (dialog.offsetHeight) return;
      if (dialog.sketchPlaced) dialog.style.insetBlock = dialog.style.top = '';
      dialog.sketchPlaced = null;
      return;
    }
    if (!dialog.sketchPlaced) {
      const height = dialog.offsetHeight, margins = getComputedStyle(dialog);
      const centred = margins.marginTop === margins.marginBottom;
      dialog.style.insetBlock = centred ? 'auto' : '0 auto';
      if (dialog.offsetHeight >= height - 1) {
        dialog.style.insetBlock = '';
        return;
      }
      dialog.sketchPlaced = centred ? 'centre' : 'start';
    }
    if (dialog.sketchPlaced === 'centre') dialog.style.top = `${Math.max(0, (innerHeight - dialog.offsetHeight) / 2)}px`;
  };
  addEventListener('resize', () => page.querySelectorAll('dialog.sketch-dialog[open]').forEach(placeDialog));
  const observer = new ResizeObserver(entries => entries.forEach(({target}) => {
    if (target.matches('dialog.sketch-dialog')) placeDialog(target);
    const w = target.clientWidth, h = target.clientHeight;
    const svg = target.querySelector(':scope > .sketch-outline');
    if (!svg) return;
    svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
    svg.firstChild.setAttribute('d', `M7 3 Q${w*.18} -.5 ${w*.38} 2.5 T${w*.7} 2 Q${w*.9} .5 ${w-7} 3 Q${w-1} 1 ${w-2} 8 Q${w+1} ${h*.45} ${w-2} ${h-8} Q${w} ${h-2} ${w-8} ${h-2} Q${w*.7} ${h+1} ${w*.5} ${h-2} T7 ${h-2} Q1 ${h-1} 2 ${h-8} Q-1 ${h*.6} 2 9 Q1 2 7 3`);
  }));
  const outlined = '.sketch-frame, .sketch-popover, .sketch-menu, .sketch-dialog, .sketch-toast, .sketch-drawer';
  const outline = frame => {
    if (frame.querySelector(':scope > .sketch-outline')) return;
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('class', 'sketch-outline');
    svg.setAttribute('aria-hidden', 'true');
    svg.append(document.createElementNS(svg.namespaceURI, 'path'));
    frame.prepend(svg);
    observer.observe(frame);
  };
  /* Line icons, drawn on a 24px grid. <i data-icon="close"></i> becomes the svg. */
  const icons = {
    close: 'M6 6l12 12M18 6L6 18', plus: 'M12 5v14M5 12h14', minus: 'M5 12h14', check: 'M5 12.5l4.5 4.5L19 7',
    'chevron-down': 'M6 9l6 6 6-6', 'chevron-up': 'M6 15l6-6 6 6', 'chevron-left': 'M15 6l-6 6 6 6', 'chevron-right': 'M9 6l6 6-6 6',
    'arrow-left': 'M19 12H5M11 6l-6 6 6 6', 'arrow-right': 'M5 12h14M13 6l6 6-6 6',
    search: 'M10.5 4a6.5 6.5 0 1 0 0 13a6.5 6.5 0 1 0 0-13zM15.5 15.5L20 20', menu: 'M4 7h16M4 12h16M4 17h16',
    more: 'M5 12h1M11.5 12h1M18 12h1', edit: 'M4 20h4L19 9l-4-4L4 16zM13.5 6.5l4 4',
    trash: 'M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13', archive: 'M4 5h16v4H4zM6 9v10h12V9M10 13h4', sliders: 'M4 7h10M18 7h2M16 5v4M4 17h4M12 17h8M10 15v4',
    settings: 'M12 9a3 3 0 1 0 0 6a3 3 0 1 0 0-6zM12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9L7 7M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1',
    comment: 'M4 5h16v11H9l-5 4z', user: 'M12 4a4 4 0 1 0 0 8a4 4 0 1 0 0-8zM4 21c1-4 4-6 8-6s7 2 8 6',
    home: 'M4 11l8-7 8 7M6 9.5V20h12V9.5', bell: 'M4 17h16c-1.3-1-2-2.5-2-4.5V10a6 6 0 0 0-12 0v2.5c0 2-.7 3.5-2 4.5zM10 20a2.3 2.3 0 0 0 4 0', inbox: 'M3 13l3-8h12l3 8v6H3zM3 13h5l1.5 3h5L16 13h5',
    calendar: 'M4 6h16v14H4zM4 10h16M8 3v4M16 3v4', copy: 'M8 8h12v12H8zM16 8V4H4v12h4',
    link: 'M10 14l4-4M9 7l2-2a4 4 0 0 1 6 6l-2 2M15 17l-2 2a4 4 0 0 1-6-6l2-2',
    upload: 'M12 16V4M7 9l5-5 5 5M4 20h16', download: 'M12 4v12M7 11l5 5 5-5M4 20h16',
    eye: 'M2 12c3-5 6.5-7 10-7s7 2 10 7c-3 5-6.5 7-10 7S5 17 2 12zM12 9a3 3 0 1 0 0 6a3 3 0 1 0 0-6z',
    filter: 'M4 5h16l-6 8v6l-4 2v-8z', external: 'M14 4h6v6M20 4l-9 9M18 14v6H4V6h6',
    info: 'M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18zM12 11v6M12 7.5v.5', warning: 'M12 3L2 20h20zM12 10v5M12 17.5v.5',
    image: 'M4 5h16v14H4zM4 16l5-5 4 4 3-3 4 4', send: 'M20 4L4 11l7 2 3 7zM11 13l9-9',
    smile: 'M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18zM8 14c1 1.5 2.4 2 4 2s3-.5 4-2M9 9.5v.5M15 9.5v.5', box: 'M4 7.5L12 3l8 4.5v9L12 21l-8-4.5zM4 7.5L12 12l8-4.5M12 12v9',
  };
  const drawIcon = slot => {
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('class', 'sketch-icon');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('aria-hidden', 'true');
    const path = document.createElementNS(svg.namespaceURI, 'path');
    path.setAttribute('d', icons[slot.dataset.icon] || icons.image);
    svg.append(path);
    slot.replaceWith(svg);
  };
  /* A pattern that needs more icons sets window.sketchGlyphs before the kit loads. <i data-glyph="name"></i> becomes the svg. */
  const drawGlyph = slot => {
    const name = slot.dataset.glyph;
    if (!window.sketchGlyphs || !window.sketchGlyphs[name]) {
      console.warn(`sketch: no glyph named "${name}"`);
      return;
    }
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('class', 'sketch-icon');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('aria-hidden', 'true');
    const path = document.createElementNS(svg.namespaceURI, 'path');
    path.setAttribute('d', window.sketchGlyphs[name]);
    svg.append(path);
    slot.replaceWith(svg);
  };

  /* Popover and menu: a trigger with data-sketch-popover="id" opens the element with that id. */
  let open = null;
  const shown = element => element.getClientRects().length > 0;
  const focusables = root => [...root.querySelectorAll('a[href], button:not(:disabled), input:not(:disabled), select, textarea, [tabindex="0"]')].filter(shown);
  const place = (layer, trigger) => {
    layer.style.maxHeight = `${innerHeight - 16}px`;
    layer.style.overflowY = '';
    if (layer.scrollHeight > layer.clientHeight) layer.style.overflowY = 'auto';
    const t = trigger.getBoundingClientRect(), w = layer.offsetWidth, h = layer.offsetHeight;
    const below = t.bottom + 8, above = t.top - h - 8;
    const top = below + h > innerHeight - 8 && above > 8 ? above : below;
    layer.style.top = `${Math.max(8, Math.min(top, innerHeight - h - 8))}px`;
    const start = t.left + w > innerWidth - 8 ? t.right - w : t.left;
    layer.style.left = `${Math.max(8, Math.min(start, innerWidth - w - 8))}px`;
  };
  const closeLayer = (returnFocus = true) => {
    if (!open) return;
    const {layer, trigger} = open;
    open = null;
    layer.hidden = true;
    trigger.setAttribute('aria-expanded', 'false');
    if (returnFocus) trigger.focus();
  };
  const openLayer = (layer, trigger, moveFocus = true) => {
    closeLayer(false);
    open = {layer, trigger};
    layer.hidden = false;
    trigger.setAttribute('aria-expanded', 'true');
    place(layer, trigger);
    if (moveFocus) focusables(layer)[0]?.focus();
  };
  const menuItems = menu => [...menu.querySelectorAll('.sketch-menu-item:not(:disabled)')].filter(shown);

  /* An open select: sketch.css draws the list where the browser has appearance: base-select.
     Every other browser paints its own list, so a sketch-menu of the options takes its place (#154). */
  const drawnList = !CSS.supports('appearance', 'base-select');
  const ownsList = target => drawnList && target.matches?.('select.sketch-input:not([multiple], :disabled)') && target.size <= 1;
  /* The list takes the field's name: the select's aria-label, or its label's words without the options. */
  const fieldName = select => select.getAttribute('aria-label') || [...select.labels].map(label => {
    const copy = label.cloneNode(true);
    copy.querySelectorAll('select, .sketch-menu').forEach(part => part.remove());
    return copy.textContent.trim();
  }).join(' ');
  let lists = 0;
  const openList = select => {
    if (!select.sketchList) {
      select.sketchList = Object.assign(document.createElement('div'), {className: 'sketch-menu', hidden: true, id: `sketch-list-${++lists}`});
      select.sketchList.setAttribute('role', 'listbox');
      select.setAttribute('aria-controls', select.sketchList.id);
      /* Next to its field, so the list stays in the same dialog and landmark as the select. */
      (select.closest('label') || select).after(select.sketchList);
      outline(select.sketchList);
    }
    const list = select.sketchList;
    list.setAttribute('aria-label', fieldName(select));
    list.querySelectorAll(':scope > :is(.sketch-menu-item, .sketch-menu-group)').forEach(item => item.remove());
    /* A hidden option stays out, and :disabled also covers an option in a disabled optgroup.
       An optgroup becomes a group with its label as a heading. */
    let group = null;
    [...select.options].forEach((option, index) => {
      if (option.hidden) return;
      const optgroup = option.parentElement.closest('optgroup');
      if (optgroup && optgroup !== group?.sketchGroup) {
        group = Object.assign(document.createElement('div'), {className: 'sketch-menu-group', sketchGroup: optgroup});
        group.setAttribute('role', 'group');
        group.setAttribute('aria-label', optgroup.label);
        if (optgroup.disabled) group.setAttribute('aria-disabled', 'true');
        const label = Object.assign(document.createElement('div'), {className: 'sketch-menu-group-label', textContent: optgroup.label});
        label.setAttribute('aria-hidden', 'true');
        group.append(label);
        list.append(group);
      } else if (!optgroup) group = null;
      const item = Object.assign(document.createElement('button'), {type: 'button', className: 'sketch-menu-item', textContent: option.text, disabled: option.matches(':disabled')});
      item.setAttribute('role', 'option');
      item.setAttribute('aria-selected', String(option.selected));
      item.sketchIndex = index;
      (group || list).append(item);
    });
    list.style.minWidth = `${select.offsetWidth}px`;
    openLayer(list, select, false);
    (list.querySelector('[aria-selected="true"]:not(:disabled)') || menuItems(list)[0])?.focus();
  };
  const chooseOption = (select, item) => {
    if (select.selectedIndex === item.sketchIndex) return;
    select.selectedIndex = item.sketchIndex;
    select.dispatchEvent(new Event('input', {bubbles: true}));
    select.dispatchEvent(new Event('change', {bubbles: true}));
  };

  /* A native dialog: data-sketch-open="id" shows it, data-sketch-close closes the nearest one. */
  const showDialog = (dialog, opener, moveFocus = true) => {
    if (dialog.open) return;
    /* Focus goes back to something that stays visible: the trigger of a menu that held the opener. */
    dialog.classList.toggle('sketch-dialog-moves', !!opener);
    opener = opener || page.querySelector(`[data-sketch-open="${dialog.id}"]`);
    dialog.sketchOpener = open?.layer.contains(opener) ? open.trigger : opener;
    dialog.showModal();
    if (!moveFocus) document.activeElement?.blur();
  };

  /* One toast at a time, announced politely, gone after four seconds. */
  let toastTimer, toastOpener;
  const hideToast = () => {
    const toast = page.querySelector(':scope > .sketch-toast:not([hidden])');
    if (!toast) return false;
    toast.hidden = true;
    clearTimeout(toastTimer);
    toastOpener?.focus();
    return true;
  };
  window.sketchToast = (text, opener) => {
    toastOpener = opener;
    let toast = page.querySelector(':scope > .sketch-toast');
    if (!toast) {
      toast = Object.assign(document.createElement('div'), {className: 'sketch-toast', hidden: true});
      toast.setAttribute('role', 'status');
      toast.append(document.createElement('span'));
      page.append(toast);
      outline(toast);
    }
    toast.lastChild.textContent = text;
    toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { toast.hidden = true; }, 4000);
  };

  const selectTab = (tab, moveFocus) => {
    tab.closest('[role="tablist"]').querySelectorAll('[role="tab"]').forEach(other => {
      const chosen = other === tab;
      other.setAttribute('aria-selected', String(chosen));
      other.tabIndex = chosen ? 0 : -1;
      const panel = document.getElementById(other.getAttribute('aria-controls'));
      if (panel) panel.hidden = !chosen;
    });
    if (moveFocus) tab.focus();
  };

  /* A split handle: the line between 2 columns of a sketch-split. It sets --pane on the split: the width of the
     column before the handle, or with "end" the column after it. The other column takes the space that is left.
     Each column keeps its --pane-min, a width in px. Without a value, the minimum is 240 px. */
  const handlePanes = handle => {
    const panes = [handle.previousElementSibling, handle.nextElementSibling];
    return handle.classList.contains('end') ? panes.reverse() : panes;
  };
  const paneMin = pane => parseFloat(getComputedStyle(pane).getPropertyValue('--pane-min')) || 240;
  const paneLimits = handle => {
    const [pane, rest] = handlePanes(handle), min = paneMin(pane), now = pane.getBoundingClientRect().width;
    return {min, max: Math.max(min, now + rest.getBoundingClientRect().width - paneMin(rest)), now};
  };
  /* Shows the width that the person chose, within the limits of the window. No chosen width shows the start width.
     The handle shows only while the 2 columns next to it show. */
  const fitPane = handle => {
    const split = handle.parentElement;
    if (handle.sketchPane == null) split.style.removeProperty('--pane');
    handle.hidden = handlePanes(handle).some(pane => !pane.offsetWidth);
    if (!handle.offsetWidth) return;
    const {min, max} = paneLimits(handle);
    if (handle.sketchPane != null) split.style.setProperty('--pane', `${Math.max(min, Math.min(handle.sketchPane, max))}px`);
    handle.setAttribute('aria-valuemin', Math.round(min));
    handle.setAttribute('aria-valuemax', Math.round(max));
    handle.setAttribute('aria-valuenow', Math.round(paneLimits(handle).now));
  };
  const paneKey = handle => `sketch-pane:${location.pathname}:${handle.id || [...page.querySelectorAll('.sketch-split-handle')].indexOf(handle)}`;
  /* A width from the person, or null for the start width. The browser keeps it for the next visit. */
  const choosePane = (handle, width) => {
    const {min, max} = paneLimits(handle);
    handle.sketchPane = width == null ? null : Math.max(min, Math.min(width, max));
    fitPane(handle);
    try {
      if (width == null) localStorage.removeItem(paneKey(handle)); else localStorage.setItem(paneKey(handle), handle.sketchPane);
    } catch {}
  };
  let paneDrag = null;

  page.addEventListener('click', event => {
    const target = event.target;
    /* A menu button opens or closes the .sketch-collapse right after it. */
    const menu = target.closest('.sketch-menu-button');
    if (menu) menu.setAttribute('aria-expanded', String(menu.getAttribute('aria-expanded') !== 'true'));
    const layerTrigger = open?.layer.contains(target) ? open.trigger : null;
    const popoverTrigger = target.closest('[data-sketch-popover]');
    if (popoverTrigger) {
      const layer = document.getElementById(popoverTrigger.dataset.sketchPopover);
      if (open?.layer === layer) closeLayer(); else openLayer(layer, popoverTrigger);
      return;
    }
    const opener = target.closest('[data-sketch-open]');
    if (opener) showDialog(document.getElementById(opener.dataset.sketchOpen), opener);
    if (target.closest('[data-sketch-close]')) {
      const dialog = target.closest('dialog');
      if (dialog) dialog.close(); else closeLayer();
    }
    if (target.matches('dialog.sketch-dialog')) {
      const r = target.getBoundingClientRect();
      if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) target.close();
    }
    const option = open && target.closest('[role="option"].sketch-menu-item');
    if (option) chooseOption(open.trigger, option);
    if (open && target.closest('.sketch-menu-item')) closeLayer();
    const chip = target.closest('.sketch-chip[aria-pressed]');
    if (chip) chip.setAttribute('aria-pressed', String(chip.getAttribute('aria-pressed') !== 'true'));
    const tab = target.closest('.sketch-tabs [role="tab"]');
    if (tab) selectTab(tab, false);
    const toast = target.closest('[data-sketch-toast]');
    if (toast) sketchToast(toast.dataset.sketchToast, layerTrigger || toast);
  });
  page.addEventListener('pointerdown', event => {
    if (open && !open.layer.contains(event.target) && !open.trigger.contains(event.target)) closeLayer(false);
    const handle = event.target.closest('.sketch-split-handle');
    if (!handle || event.button) return;
    /* The width follows the pointer, with no duration. */
    paneDrag = {handle, from: paneLimits(handle).now, x: event.clientX, way: handle.classList.contains('end') ? -1 : 1};
    handle.setPointerCapture(event.pointerId);
  });
  page.addEventListener('pointermove', event => {
    if (paneDrag) choosePane(paneDrag.handle, paneDrag.from + paneDrag.way * (event.clientX - paneDrag.x));
  });
  page.addEventListener('lostpointercapture', () => { paneDrag = null; });
  page.addEventListener('dblclick', event => {
    const handle = event.target.closest('.sketch-split-handle');
    if (handle) choosePane(handle, null);
  });
  page.addEventListener('mousedown', event => {
    if (!ownsList(event.target)) return;
    event.preventDefault();
    event.target.focus();
    if (open?.trigger === event.target) closeLayer(); else openList(event.target);
  });
  page.addEventListener('keydown', event => {
    if (event.key === 'Escape' && open) { event.preventDefault(); closeLayer(); return; }
    if (event.key === 'Escape' && !event.target.closest('dialog') && hideToast()) { event.preventDefault(); return; }
    if (ownsList(event.target) && [' ', 'Enter', 'ArrowDown', 'ArrowUp'].includes(event.key)) { event.preventDefault(); openList(event.target); return; }
    const menuTrigger = event.target.closest?.('[data-sketch-popover]');
    if (event.key === 'ArrowDown' && menuTrigger && open?.trigger !== menuTrigger && document.getElementById(menuTrigger.dataset.sketchPopover)?.matches('.sketch-menu')) {
      event.preventDefault();
      menuTrigger.click();
      return;
    }
    const menu = event.target.closest('.sketch-menu');
    if (menu && ['ArrowDown', 'ArrowUp', 'Home', 'End'].includes(event.key)) {
      const items = menuItems(menu), at = items.indexOf(event.target);
      const next = {ArrowDown: at + 1, ArrowUp: at - 1, Home: 0, End: items.length - 1}[event.key];
      items[(next + items.length) % items.length]?.focus();
      event.preventDefault();
    }
    /* The arrow keys move the line by 16 px. Home and End give the column its smallest and its largest width. Enter gives the start width. */
    const handle = event.target.closest('.sketch-split-handle');
    if (handle && ['ArrowLeft', 'ArrowRight', 'Home', 'End', 'Enter'].includes(event.key)) {
      const {min, max, now} = paneLimits(handle), step = handle.classList.contains('end') ? -16 : 16;
      choosePane(handle, {ArrowLeft: now - step, ArrowRight: now + step, Home: min, End: max, Enter: null}[event.key]);
      event.preventDefault();
    }
    const stripTab = event.target.closest('.sketch-strip-name[role="tab"]');
    if (stripTab) {
      const strip = stripTab.closest('.sketch-strip'), tabs = [...strip.querySelectorAll('[role="tab"]')], at = tabs.indexOf(stripTab);
      const next = {ArrowRight: at + 1, ArrowLeft: at - 1, Home: 0, End: tabs.length - 1}[event.key];
      if (next !== undefined) {
        const reached = tabs[(next + tabs.length) % tabs.length];
        reached.focus();
        reached.click();
        if (!reached.isConnected) strip.querySelector('[role="tab"][aria-selected="true"]')?.focus();
        event.preventDefault();
      } else if (event.key === 'Delete' || event.key === 'Backspace') {
        stripTab.closest('.sketch-strip-tab').querySelector('.sketch-strip-close')?.click();
        event.preventDefault();
      }
    }
    const tab = event.target.closest('.sketch-tabs [role="tab"]');
    if (tab && ['ArrowRight', 'ArrowLeft', 'Home', 'End'].includes(event.key)) {
      const tabs = [...tab.parentElement.querySelectorAll('[role="tab"]')], at = tabs.indexOf(tab);
      const next = {ArrowRight: at + 1, ArrowLeft: at - 1, Home: 0, End: tabs.length - 1}[event.key];
      selectTab(tabs[(next + tabs.length) % tabs.length], true);
      event.preventDefault();
    }
  });
  addEventListener('resize', () => open && place(open.layer, open.trigger));

  /* States: each [data-state="id"] is one screen. The address #id shows it; no address shows the
     first. An overlay marked data-open inside a state opens with it, so a review can link to it. */
  let navigated = false;
  const showState = (moveFocus = navigated) => {
    const states = [...page.querySelectorAll('[data-state]')];
    if (!states.length) return;
    const current = states.find(state => state.dataset.state === location.hash.slice(1)) || states[0];
    closeLayer(false);
    page.querySelectorAll('dialog[open]').forEach(dialog => dialog.close());
    states.forEach(state => { state.hidden = state !== current; });
    current.querySelectorAll('[data-open]').forEach(layer => {
      if (layer.matches('dialog')) { showDialog(layer, null, moveFocus); return; }
      const trigger = page.querySelector(`[data-sketch-popover="${layer.id}"]`);
      if (trigger) openLayer(layer, trigger, moveFocus);
    });
  };
  addEventListener('hashchange', () => { navigated = true; showState(true); });

  /* A strip of tabs, the kit part sketch-strip. The script lays each visible strip again after a change of its size, of its tabs or of the
     open tab, and after the font loads. sketch.strip.select(tab) gives the open mark to one tab of a strip. A click on a tab or a close
     button is the page's own handler. The arrow keys, Home and End click the tab that they reach, and Delete and Backspace click its close button. */
  const stripFade = strip => {
    strip.style.setProperty('--fade-start', strip.scrollLeft > 0 ? '16px' : '0px');
    strip.style.setProperty('--fade-end', strip.scrollLeft + strip.clientWidth < strip.scrollWidth - 1 ? '16px' : '0px');
  };
  const stripLay = strip => {
    if (!strip.getClientRects().length) return;
    /* A tab keeps the width of a name that fits. A tab with a longer name gets narrower before the strip scrolls. */
    strip.querySelectorAll('.sketch-strip-tab').forEach(tab => {
      const label = tab.querySelector('.sketch-strip-label'), words = document.createRange();
      words.selectNodeContents(label);
      tab.style.minWidth = '';
      const limits = getComputedStyle(tab), fit = Math.ceil(tab.offsetWidth - label.clientWidth + words.getBoundingClientRect().width);
      if (fit <= parseFloat(limits.maxWidth)) tab.style.minWidth = `${Math.max(fit, parseFloat(limits.minWidth))}px`;
    });
    /* The open tab stays in view in a strip that scrolls, clear of the fades. */
    const mark = strip.querySelector('[data-on]');
    if (mark) {
      const start = mark.offsetLeft - 16, end = mark.offsetLeft + mark.offsetWidth + 16;
      if (start < strip.scrollLeft) strip.scrollLeft = Math.max(0, start);
      else if (end > strip.scrollLeft + strip.clientWidth) strip.scrollLeft = end - strip.clientWidth;
    }
    stripFade(strip);
  };
  let stripFrame = 0;
  const stripsLay = () => {
    cancelAnimationFrame(stripFrame);
    stripFrame = requestAnimationFrame(() => page.querySelectorAll('.sketch-strip').forEach(stripLay));
  };
  const stripSize = new ResizeObserver(stripsLay);
  const stripChange = new MutationObserver(stripsLay);
  window.sketch = window.sketch || {};
  window.sketch.strip = {
    select: tab => {
      tab.closest('[role="tablist"]').querySelectorAll('[role="tab"]').forEach(other => {
        other.setAttribute('aria-selected', String(other === tab));
        other.tabIndex = other === tab ? 0 : -1;
        other.closest('.sketch-strip-tab').toggleAttribute('data-on', other === tab);
      });
    },
  };
  document.addEventListener('scroll', event => { if (event.target.matches?.('.sketch-strip')) stripFade(event.target); }, true);
  document.fonts.ready.then(stripsLay);

  /* The seven named motions. sketch.motion(element, name) runs one and returns the promise of its
     end. The duration and the easing are the --sketch-motion-<name> custom properties in sketch.css,
     so the script and the CSS classes run the same motion. With reduced motion, the motion ends at once. */
  const motions = {
    open: [{opacity: 0}, {opacity: 1}],
    close: [{opacity: 1}, {opacity: 0}],
    dismiss: [{opacity: 1, translate: '0 0'}, {opacity: 0, translate: '0 24px'}],
    'move-in': [{transform: 'translateX(100%)'}, {transform: 'none'}],
    'move-out': [{transform: 'none'}, {transform: 'translateX(100%)'}],
    layout: [{opacity: 0, transform: 'translateY(8px)'}, {opacity: 1, transform: 'none'}],
    push: [{transform: 'scale(1)'}, {transform: 'scale(0.96)'}, {transform: 'scale(1)'}],
  };
  /* A CSS time such as "120ms", "0.5s" or "300" becomes milliseconds. */
  const toMilliseconds = value => {
    const text = String(value).trim();
    if (text.endsWith('ms')) return parseFloat(text) || 0;
    if (text.endsWith('s')) return (parseFloat(text) || 0) * 1000;
    return parseFloat(text) || 0;
  };
  window.sketch = window.sketch || {};
  const exitMotions = new Set(['close', 'dismiss', 'move-out']);
  window.sketch.glyphs = window.sketch.glyphs || window.sketchGlyphs || (window.sketchGlyphs = {});
  window.sketchGlyphs = window.sketch.glyphs;
  window.sketch.toast = window.sketchToast;
  window.sketch.motion = (element, name) => {
    const keyframes = motions[name];
    if (!keyframes) return Promise.reject(new Error(`No sketch motion named "${name}"`));
    const style = getComputedStyle(element);
    const duration = toMilliseconds(style.getPropertyValue(`--sketch-motion-${name}-duration`));
    const easing = style.getPropertyValue(`--sketch-motion-${name}-easing`).trim() || 'ease';
    element.sketchMotion?.cancel();
    element.style.removeProperty('opacity');
    element.style.removeProperty('translate');
    element.style.removeProperty('transform');
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
      if (exitMotions.has(name)) {
        const end = keyframes[keyframes.length - 1];
        Object.entries(end).forEach(([property, value]) => { element.style[property] = value; });
      }
      return Promise.resolve();
    }
    /* CSS applies the easing to each pair of keyframes, so copy it onto each keyframe and keep the
       whole animation linear. This gives a motion with three keyframes, such as push, the same
       timing in the script as in its CSS class. */
    const eased = keyframes.map((keyframe, index) =>
      index < keyframes.length - 1 ? { ...keyframe, easing } : keyframe);
    const fill = exitMotions.has(name) ? 'forwards' : 'none';
    const animation = element.animate(eased, { duration, easing: 'linear', fill });
    element.sketchMotion = animation;
    if (!exitMotions.has(name)) animation.finished.then(() => animation.cancel(), () => {});
    return animation.finished;
  };

  window.sketch.dayStrip = (root, { days, onChange, words = {} }) => {
    const word = { all: 'All days', group: 'Actions on each day', action: 'action', actions: 'actions', none: 'no actions', showAll: 'Show all days.', ...words };
    document.documentElement.classList.add('sketch-day-strip-page');
    root.classList.add('sketch-day-strip');
    root.innerHTML = `<div class="sketch-day-strip-controls"><button type="button" class="sketch-chip soft" data-clear><span>${word.all}</span><i data-icon="close"></i></button></div><div class="sketch-day-strip-scroll"><div class="sketch-day-strip-days" role="group" aria-label="${word.group}"></div><div class="sketch-day-strip-months" aria-hidden="true"></div></div>`;
    const scroll = root.querySelector('.sketch-day-strip-scroll');
    const strip = root.querySelector('[role="group"]');
    const months = root.querySelector('.sketch-day-strip-months');
    const chip = root.querySelector('[data-clear]');
    drawIcon(chip.querySelector('[data-icon]'));
    const formatter = new Intl.DateTimeFormat('en-GB', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });
    const label = at => formatter.format(new Date(days[at].date));
    const short = at => new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' }).format(new Date(days[at].date));
    const most = Math.max(1, ...days.map(day => day.count));
    const buttons = days.map((day, at) => {
      const button = Object.assign(document.createElement('button'), { type: 'button', className: 'sketch-day-strip-day' });
      button.dataset.day = day.date;
      button.setAttribute('aria-label', `${label(at)}, ${day.count ? `${day.count} ${day.count === 1 ? word.action : word.actions}` : word.none}`);
      button.title = button.getAttribute('aria-label');
      const figure = document.createElement('i');
      figure.className = day.count ? 'sketch-day-strip-bar' : 'sketch-dot hollow';
      figure.setAttribute('aria-hidden', 'true');
      if (day.count) figure.style.height = `${day.count / most * 56}px`;
      const date = document.createElement('span');
      date.textContent = Number(day.date.slice(8));
      button.append(figure, date);
      strip.append(button);
      return button;
    });
    const groups = [];
    days.forEach(day => {
      const month = day.date.slice(0, 7);
      if (groups.at(-1)?.month === month) groups.at(-1).count++;
      else groups.push({ month, count: 1 });
    });
    groups.forEach(group => {
      const name = document.createElement('span');
      name.textContent = new Intl.DateTimeFormat('en-GB', { month: 'short', year: 'numeric', timeZone: 'UTC' }).format(new Date(`${group.month}-01`));
      const month = document.createElement('div');
      month.style.gridColumn = `span ${group.count}`;
      name.className = 'sketch-day-strip-month';
      month.append(name);
      months.append(month);
    });
    months.style.gridTemplateColumns = `repeat(${days.length}, minmax(44px, 1fr))`;
    let from = null, to = null, anchor = null, focus = days.length - 1, dragging = false, atEnd = false;
    const paint = () => {
      if (from !== null) atEnd = false;
      buttons.forEach((button, at) => {
        const inside = from !== null && at >= from && at <= to;
        button.setAttribute('aria-pressed', String(inside));
        button.toggleAttribute('data-first', inside && at === from);
        button.toggleAttribute('data-last', inside && at === to);
        button.tabIndex = at === focus ? 0 : -1;
      });
      chip.firstElementChild.textContent = from === null ? word.all : from === to ? short(from) : `${short(from)} – ${short(to)}`;
      chip.querySelector('.sketch-icon').toggleAttribute('hidden', from === null);
      chip.setAttribute('aria-label', from === null ? word.all : `${chip.firstElementChild.textContent}. ${word.showAll}`);
    };
    const notify = () => onChange?.({ from: days[from]?.date ?? null, to: days[to]?.date ?? null, focus: days[focus]?.date });
    const pick = (at, extend) => {
      if (!extend || anchor === null) anchor = at;
      focus = at;
      [from, to] = [Math.min(anchor, at), Math.max(anchor, at)];
      paint();
    };
    const atPoint = event => buttons.indexOf(document.elementFromPoint(event.clientX, event.clientY)?.closest('.sketch-day-strip-day'));
    let hold = null, touch = null;
    const cancelHold = () => { clearTimeout(hold); hold = null; touch = null; };
    const start = (at, extend) => {
      dragging = true;
      pick(at, extend);
      buttons[at].focus({ preventScroll: true });
    };
    const move = event => {
      const box = scroll.getBoundingClientRect();
      if (event.clientX < box.left + 24) scroll.scrollLeft -= 44;
      if (event.clientX > box.right - 24) scroll.scrollLeft += 44;
      const at = atPoint(event);
      if (at >= 0) pick(at, true);
    };
    strip.addEventListener('pointerdown', event => {
      const at = buttons.indexOf(event.target.closest('.sketch-day-strip-day'));
      if (at < 0 || event.button) return;
      if (event.pointerType === 'touch') {
        touch = { x: event.clientX, y: event.clientY };
        hold = setTimeout(() => { hold = null; start(at, false); }, 400);
      } else {
        event.preventDefault();
        strip.setPointerCapture(event.pointerId);
        start(at, event.shiftKey);
      }
    });
    strip.addEventListener('pointermove', event => {
      if (touch && !dragging && Math.hypot(event.clientX - touch.x, event.clientY - touch.y) > 8) cancelHold();
      if (dragging && event.pointerType !== 'touch') move(event);
    });
    strip.addEventListener('touchmove', event => {
      if (!dragging) return;
      event.preventDefault();
      move(event.touches[0]);
    }, { passive: false });
    const release = () => {
      cancelHold();
      if (!dragging) return;
      dragging = false;
      buttons[focus].focus({ preventScroll: true });
      notify();
    };
    strip.addEventListener('pointerup', event => { if (event.pointerType !== 'touch') release(); });
    strip.addEventListener('pointercancel', event => { if (event.pointerType !== 'touch') release(); else if (!dragging) cancelHold(); });
    strip.addEventListener('touchend', event => { if (dragging) event.preventDefault(); release(); });
    strip.addEventListener('touchcancel', release);
    strip.addEventListener('contextmenu', event => { if (touch || dragging) event.preventDefault(); });
    strip.addEventListener('click', event => {
      const at = buttons.indexOf(event.target.closest('.sketch-day-strip-day'));
      if (at >= 0 && (event.detail === 0 || event.pointerType === 'touch')) { pick(at, event.shiftKey); notify(); }
    });
    strip.addEventListener('keydown', event => {
      const at = buttons.indexOf(event.target.closest('.sketch-day-strip-day'));
      const next = { ArrowLeft: at - 1, ArrowRight: at + 1, Home: 0, End: days.length - 1 }[event.key];
      if (at < 0 || next === undefined) return;
      event.preventDefault();
      focus = Math.max(0, Math.min(days.length - 1, next));
      if (event.shiftKey) { anchor = from === null ? at : at === to ? from : at === from ? to : at; pick(focus, true); }
      paint();
      buttons[focus].focus();
      if (event.shiftKey) notify();
    });
    chip.addEventListener('click', () => { from = to = anchor = null; paint(); buttons[focus]?.focus(); notify(); });
    paint();
    const position = () => {
      if (!scroll.clientWidth || root.dataset.positioned) return;
      if (from === null) {
        scroll.scrollLeft = scroll.scrollWidth;
        const end = scroll.scrollLeft;
        atEnd = true;
        scroll.addEventListener('scroll', () => { if (scroll.scrollLeft !== end) atEnd = false; });
        // Why: a last month with 1 day has a label wider than its column, so the loaded font changes the scroll width.
        document.fonts.ready.then(() => { if (atEnd) scroll.scrollLeft = scroll.scrollWidth; });
      }
      else {
        const left = scroll.getBoundingClientRect().left;
        const start = buttons[from].getBoundingClientRect().left - left + scroll.scrollLeft;
        const end = buttons[to].getBoundingClientRect().right - left + scroll.scrollLeft;
        scroll.scrollLeft = end - start > scroll.clientWidth ? start : Math.max(end - scroll.clientWidth, Math.min(scroll.scrollLeft, start));
      }
      root.dataset.positioned = 'true';
    };
    const resize = new ResizeObserver(position);
    resize.observe(scroll);
    return {
      setRange(first, last) {
        from = first === null ? null : days.findIndex(day => day.date === first);
        to = last === null ? null : days.findIndex(day => day.date === last);
        if (from < 0 || to < 0) from = to = null;
        anchor = from;
        if (to !== null) focus = to;
        paint();
        position();
      },
      focus(date) { buttons.find(button => button.dataset.day === date)?.focus(); },
      setCounts(counts) {
        days.forEach((day, at) => { day.count = counts[day.date] || 0; });
        const peak = Math.max(1, ...days.map(day => day.count));
        buttons.forEach((button, at) => {
          const count = days[at].count, figure = button.firstElementChild;
          figure.className = count ? 'sketch-day-strip-bar' : 'sketch-dot hollow';
          figure.style.height = count ? `${count / peak * 56}px` : '';
          button.setAttribute('aria-label', `${label(at)}, ${count ? `${count} ${count === 1 ? word.action : word.actions}` : word.none}`);
          button.title = button.getAttribute('aria-label');
        });
      }
    };
  };

  window.initSketch = () => {
    page.querySelectorAll('i[data-icon]').forEach(drawIcon);
    page.querySelectorAll('i[data-glyph]').forEach(drawGlyph);
    page.querySelectorAll(outlined).forEach(outline);
    page.querySelectorAll('.sketch-popover, .sketch-menu, .sketch-dialog').forEach(layer => {
      if (!layer.matches('dialog, .sketch-dialog')) layer.hidden = !open || open.layer !== layer;
      if (!layer.sketchReady) {
        layer.sketchReady = true;
        /* A layer taller than the screen scrolls, and its outline stays on the visible box. */
        layer.addEventListener('scroll', () => {
          const svg = layer.querySelector(':scope > .sketch-outline');
          if (svg) svg.style.transform = `translateY(${layer.scrollTop}px)`;
        });
        if (layer.matches('dialog')) layer.addEventListener('close', () => layer.sketchOpener?.focus());
      }
      if (layer.matches('.sketch-menu:not([role="listbox"])')) {
        layer.setAttribute('role', 'menu');
        layer.querySelectorAll('.sketch-menu-item').forEach(item => item.setAttribute('role', 'menuitem'));
      }
    });
    page.querySelectorAll('[data-sketch-popover]').forEach(trigger => {
      trigger.setAttribute('aria-controls', trigger.dataset.sketchPopover);
      trigger.setAttribute('aria-haspopup', document.getElementById(trigger.dataset.sketchPopover)?.matches('.sketch-menu') ? 'menu' : 'dialog');
      if (!trigger.hasAttribute('aria-expanded')) trigger.setAttribute('aria-expanded', 'false');
    });
    page.querySelectorAll('.sketch-split > .sketch-split-handle').forEach(handle => {
      if (handle.sketchReady) return;
      handle.sketchReady = true;
      handle.setAttribute('role', 'separator');
      handle.setAttribute('aria-orientation', 'vertical');
      if (!handle.hasAttribute('aria-label')) handle.setAttribute('aria-label', 'Column width');
      handle.tabIndex = 0;
      const [pane, rest] = handlePanes(handle);
      if (pane.id) handle.setAttribute('aria-controls', pane.id);
      try { handle.sketchPane = parseFloat(localStorage.getItem(paneKey(handle))) || null; } catch { handle.sketchPane = null; }
      const fit = new ResizeObserver(() => fitPane(handle));
      fit.observe(pane);
      fit.observe(rest);
    });
    page.querySelectorAll('.sketch-tabs').forEach(list => {
      list.setAttribute('role', 'tablist');
      const tabs = [...list.querySelectorAll('[role="tab"]')];
      const chosen = tabs.find(tab => tab.getAttribute('aria-selected') === 'true') || tabs[0];
      if (chosen) selectTab(chosen, false);
    });
    page.querySelectorAll('.sketch-strip').forEach(strip => {
      if (strip.sketchReady) return;
      strip.sketchReady = true;
      stripSize.observe(strip);
      stripChange.observe(strip, {childList: true, subtree: true, characterData: true, attributeFilter: ['data-on']});
    });
    applyTheme();
    showState();
  };
  window.sketch.init = window.initSketch;
  window.initSketch();
})();
