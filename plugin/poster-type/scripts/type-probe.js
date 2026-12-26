// type-probe: measures the typography of the page it runs in. Read-only: changes nothing, sends nothing.
// Run it as one expression in a browser page; it returns a plain object.
(() => {
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && s.visibility !== 'hidden' && +s.opacity > 0.05 && s.display !== 'none'; };
  const own = el => [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.nodeValue).join(' ').replace(/\s+/g, ' ').trim();
  const add = (o, k, n = 1) => (o[k] = (o[k] || 0) + n, o);
  const top = (o, n = 12) => Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, n).map(([k, v]) => k + ': ' + v);
  const r1 = x => Math.round(x * 10) / 10, r2 = x => Math.round(x * 100) / 100, r3 = x => Math.round(x * 1000) / 1000;
  const fam = {}, sizes = {}, weights = {}, lefts = {}, styles = {}, flags = [], glyphs = {};
  const flag = (id, el, note) => flags.push({ id, note, text: (el.innerText || '').replace(/\s+/g, ' ').slice(0, 50) });
  const els = [...document.body.querySelectorAll('*')].filter(e => !/^(SCRIPT|STYLE|NOSCRIPT|SVG|PATH|TITLE|OPTION)$/i.test(e.tagName) && own(e) && vis(e));
  let bodySize = 0, bodyChars = 0, maxSize = 0; const reading = {};
  const rows = els.map(el => {
    const s = getComputedStyle(el), t = own(el), size = parseFloat(s.fontSize);
    const lh = s.lineHeight === 'normal' ? null : parseFloat(s.lineHeight) / size;
    const tr = s.letterSpacing === 'normal' ? 0 : parseFloat(s.letterSpacing) / size;
    const f = s.fontFamily.split(',')[0].replace(/["']/g, '');
    add(fam, f, t.length); add(sizes, r1(size), t.length); add(weights, s.fontWeight, t.length);
    add(styles, [f, r1(size), s.fontWeight, lh ? r2(lh) : 'normal', r3(tr) + 'em', s.textTransform === 'uppercase' ? 'CAPS' : ''].join(' | ').trim(), t.length);
    maxSize = Math.max(maxSize, size); if (t.length > 80) add(reading, r1(size), t.length);
    return { el, s, t, size, lh, tr };
  });
  for (const [k, v] of Object.entries(sizes)) if (v > bodyChars) { bodyChars = v; bodySize = +k; }
  // line boxes: measure, last line, words left hanging at a line end
  const lines = el => { const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), out = []; let n, cnt = 0;
    while ((n = w.nextNode()) && cnt < 1500) { const re = /\S+/g; let m;
      while ((m = re.exec(n.nodeValue)) && cnt++ < 1500) { const g = document.createRange(); g.setStart(n, m.index); g.setEnd(n, m.index + m[0].length);
        const b = g.getClientRects()[0]; if (!b) continue; const L = out[out.length - 1];
        if (L && Math.abs(L.y - b.top) < b.height * .6) { L.w.push(m[0]); } else out.push({ y: b.top, w: [m[0]] }); } }
    return out.map(l => l.w.join(' ')); };
  const short = /^(a|an|the|in|on|of|to|or|at|by|as|is|for|and|with|в|во|на|и|а|с|со|к|о|об|у|от|до|из|за|по|не|для|e|o|os|as|de|da|do|em|no|na|um|uma|com|por|para)$/i;
  for (const { el, s, t, size, lh, tr } of rows) {
    const heading = size >= bodySize * 1.5 && size >= 24, caps = s.textTransform === 'uppercase' || (t.length > 3 && t === t.toUpperCase() && /\p{L}/u.test(t));
    if (size < 12) flag('T-SIZE-MIN', el, r1(size) + 'px');
    if (heading && lh && lh > (size >= 32 ? 1.25 : 1.36)) flag('T-LEAD-HEAD', el, r1(size) + 'px, line-height ' + r2(lh));
    if (size >= 64 && tr > -0.01 && !caps) flag('T-TRACK-HEAD', el, r1(size) + 'px, tracking ' + r3(tr) + 'em');
    if (caps && size <= 14 && tr < 0.02) flag('T-TRACK-CAPS', el, r1(size) + 'px caps, tracking ' + r3(tr) + 'em');
    if (t.length > 40) {
      const ls = lines(el); if (ls.length > 1) {
        const full = ls.slice(0, -1), avg = full.reduce((a, l) => a + l.length, 0) / full.length;
        if (!heading && t.length > 120) { if (avg > 80) flag('T-MEASURE-LONG', el, Math.round(avg) + ' characters a line');
          if (avg < 32) flag('T-MEASURE-SHORT', el, Math.round(avg) + ' characters a line');
          if (lh && lh < 1.4) flag('T-LEAD-TEXT', el, r1(size) + 'px, line-height ' + r2(lh)); }
        const last = ls[ls.length - 1]; if (last.split(' ').length === 1 && last.length < 9) flag('T-WIDOW', el, 'last line: ' + last);
        const hang = full.filter(l => short.test(l.split(' ').pop())); if (hang.length) flag('T-HANG', el, hang.length + ' line(s) end on: ' + hang.map(l => l.split(' ').pop()).join(', ')); } }
    if (/(^|\s)"|"(\s|$|[.,])/.test(t)) flag('T-QUOTES', el, 'straight quotes');
    if (/\p{L}'\p{L}/u.test(t)) flag('T-APOS', el, 'straight apostrophe');
    if (/\s-\s|\d-\d/.test(t) && !/\d{4}-\d\d-\d\d|\+?\d[\d ]*-\d{3,}/.test(t)) flag('T-DASH', el, 'hyphen used as a dash');
    if (/\d\s?x\s?\d/i.test(t)) flag('T-TIMES', el, 'letter x used as a multiplication sign');
    if (/\.\.\./.test(t)) flag('T-ELLIPSIS', el, 'three full stops');
    if (/^(H1|H2|H3|P|LI)$/.test(el.tagName) || heading) add(lefts, Math.round(el.getBoundingClientRect().left + parseFloat(s.paddingLeft)));
    for (const c of t) if (c > '\u007f') add(glyphs, c);
  }
  const tables = [...document.querySelectorAll('td')].filter(e => /^[\s\d.,%€$£+-]+$/.test(e.innerText || 'x'));
  const notTab = tables.filter(e => !/tabular/.test(getComputedStyle(e).fontVariantNumeric)).length;
  if (notTab) flags.push({ id: 'T-NUM', note: notTab + ' numeric cells without tabular figures', text: '' });
  const radii = {}, strokes = {};
  for (const e of [...document.body.querySelectorAll('*')].slice(0, 4000)) { if (!vis(e)) continue; const s = getComputedStyle(e);
    if (s.borderRadius !== '0px' && !/ /.test(s.borderRadius)) add(radii, parseFloat(s.borderRadius) > 200 || /50%/.test(s.borderRadius) ? 'full' : s.borderRadius);
    if (s.borderTopStyle !== 'none' && parseFloat(s.borderTopWidth) > 0) add(strokes, s.borderTopWidth); }
  const byId = {}; flags.forEach(f => (byId[f.id] = byId[f.id] || []).push(f));
  return {
    viewport: innerWidth + 'x' + innerHeight, lang: document.documentElement.lang || '(none)',
    families: top(fam), mostUsedSize: bodySize, readingSizes: top(reading, 4), maxSize: r1(maxSize), sizeContrast: r1(maxSize / bodySize) + ':1',
    sizesInUse: Object.keys(sizes).length, sizes: top(sizes, 16), weights: top(weights), styles: top(styles, 12),
    leftEdges: top(lefts, 10), radii: top(radii, 8), strokes: top(strokes, 6),
    facesLoaded: [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '') + ' ' + f.weight + (f.style === 'italic' ? ' italic' : '')).filter((x, i, a) => a.indexOf(x) === i).slice(0, 20),
    nonAscii: top(glyphs, 14),
    flags: Object.fromEntries(Object.entries(byId).map(([k, v]) => [k, { count: v.length, examples: v.slice(0, 4).map(x => x.note + (x.text ? ' — ' + x.text : '')) }]))
  };
})()
