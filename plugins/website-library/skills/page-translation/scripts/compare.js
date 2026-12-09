// Part of Elucidata's Website Library Correction and Translation Skill · Created by Akash Gupta · © 2026 Akash Gupta. See NOTICE.
// compare.js · READ-ONLY. Paste the whole file into one use_figma call after filling in CONFIG. It never writes.
// Modes:
//   spec : compares the build with its reference, layer by layer (matched by name and position among same-named siblings).
//   fit  : checks the build on its own: overflow, content box, text wrapping, side-by-side alignment, fractions, hygiene, icons;
//          with device 'tablet' also the Page Translation › Tablet rules (fit › tablet, each item names its rule).
//   copy : compares every visible text in the original section with the build.
//   all  : all three.
const CONFIG = {
  mode: 'all',
  build: '{{BUILD_ID}}',      // the built section or part
  ref: '{{REF_ID}}',          // Must: the component variant · Format: the Organisms frame · Example: the Tech Page section
  level: 'must',              // 'must' | 'format' | 'example'
  depth: 99,                  // how deep the spec compare goes; use 1 for a Format shell
  original: '{{ORIGINAL_ID}}',// the original section, for the copy check ('' to skip)
  device: 'desktop',          // 'desktop' | 'tablet' | 'mobile' (tablet and mobile flag forced line breaks; tablet adds the Tablet rules)
  theme: '',                  // 'dark' | 'luminous': the Tablet alignment check (Dark centred, Luminous left); '' skips it
  limit: 150                  // most rows returned per list
};

// Line breaks: \n and the line separator (built from its char code so pasting can't break the script).
const LS = String.fromCharCode(8232), BREAK = new RegExp('[\\n' + LS + ']'), SPACE_BREAK = new RegExp(' [\\n' + LS + ']| $');
const r2 = v => (typeof v === 'number' ? Math.round(v * 100) / 100 : v);
const hex = c => '#' + [c.r, c.g, c.b].map(v => Math.round(v * 255).toString(16).padStart(2, '0')).join('');
const styleCache = new Map();
async function styleName(id) {
  if (id === figma.mixed) return 'mixed';
  if (!id || typeof id !== 'string') return '';
  if (!styleCache.has(id)) {
    const s = await figma.getStyleByIdAsync(id);
    styleCache.set(id, s ? (s.remote ? 'FROM ANOTHER FILE: ' : '') + s.name : 'missing style');
  }
  return styleCache.get(id);
}
function paints(list) {
  if (list === figma.mixed) return 'mixed';
  if (!list || !list.length) return 'none';
  const v = list.filter(p => p.visible !== false);
  if (!v.length) return 'none';
  return v.map(p => (p.type === 'SOLID' ? hex(p.color) + (p.opacity < 1 ? '@' + r2(p.opacity) : '') : p.type)).join('+');
}
function effects(list) {
  if (!list || !list.length) return 'none';
  return list.filter(e => e.visible !== false).map(e => [e.type, r2(e.radius), e.spread !== undefined ? r2(e.spread) : '', e.offset ? r2(e.offset.x) + ',' + r2(e.offset.y) : '', e.color ? hex(e.color) + '@' + r2(e.color.a) : ''].filter(x => x !== '').join(' ')).join(' + ') || 'none';
}
const isAL = n => n && 'layoutMode' in n && n.layoutMode !== 'NONE';
function sizingH(n) { try { return n.layoutSizingHorizontal; } catch (e) { return 'FIXED'; } }
function sizingV(n) { try { return n.layoutSizingVertical; } catch (e) { return 'FIXED'; } }

// Nothing on a page stays linked. In a reference, instances and components count as frames of layers.
// Icons are rebuilt from the Icon component with the page's own drawing in the Glyph, so the spec compare checks the
// Glyph frame itself and leaves its drawing out; the fit check measures the drawing against the locked drawing size (fit › icons).
async function props(n) {
  const p = { type: n.type === 'INSTANCE' || n.type === 'COMPONENT' ? 'FRAME' : n.type, visible: n.visible };
  const parentAL = isAL(n.parent) && n.layoutPositioning !== 'ABSOLUTE';
  if ('opacity' in n) p.opacity = r2(n.opacity);
  if ('blendMode' in n) p.blend = n.blendMode;
  if ('rotation' in n) p.rotation = r2(n.rotation);
  if ('isMask' in n) p.mask = n.isMask;
  if (isAL(n.parent)) { p.sizingH = sizingH(n); p.sizingV = sizingV(n); p.positioning = n.layoutPositioning; }
  // sizes: only values that are set, never sizes that come from content
  let fixW = sizingH(n) === 'FIXED', fixH = sizingV(n) === 'FIXED';
  if (n.type === 'TEXT') { fixW = fixW && n.textAutoResize !== 'WIDTH_AND_HEIGHT'; fixH = fixH && (n.textAutoResize === 'NONE' || n.textAutoResize === 'TRUNCATE'); }
  if (fixW) p.width = r2(n.width);
  if (fixH) p.height = r2(n.height);
  if (!parentAL && n.parent && n.parent.type !== 'PAGE') { p.x = r2(n.x); p.y = r2(n.y); }
  if ('minWidth' in n) { p.minW = n.minWidth; p.maxW = n.maxWidth; p.minH = n.minHeight; p.maxH = n.maxHeight; }
  if (isAL(n)) {
    p.layout = n.layoutMode; p.wrap = n.layoutWrap;
    p.padding = [n.paddingTop, n.paddingRight, n.paddingBottom, n.paddingLeft].map(r2).join('/');
    p.gap = r2(n.itemSpacing);
    if (n.layoutWrap === 'WRAP') p.gap2 = r2(n.counterAxisSpacing);
    p.alignMain = n.primaryAxisAlignItems; p.alignCross = n.counterAxisAlignItems;
    p.strokesInLayout = n.strokesIncludedInLayout;
  }
  if ('clipsContent' in n) p.clip = n.clipsContent;
  if ('cornerRadius' in n) p.radius = n.cornerRadius === figma.mixed ? [n.topLeftRadius, n.topRightRadius, n.bottomRightRadius, n.bottomLeftRadius].map(r2).join('/') : r2(n.cornerRadius);
  if ('cornerSmoothing' in n) p.smoothing = r2(n.cornerSmoothing);
  if ('fills' in n && n.type !== 'TEXT') p.fill = (await styleName(n.fillStyleId)) || paints(n.fills);
  if ('strokes' in n) {
    p.stroke = (await styleName(n.strokeStyleId)) || paints(n.strokes);
    if (n.strokes.length) {
      p.strokeW = n.strokeWeight === figma.mixed || 'strokeTopWeight' in n ? ['strokeTopWeight', 'strokeRightWeight', 'strokeBottomWeight', 'strokeLeftWeight'].map(k => (k in n ? r2(n[k]) : r2(n.strokeWeight))).join('/') : r2(n.strokeWeight);
      p.strokeAlign = n.strokeAlign;
      p.dash = (n.dashPattern || []).join(',') || 'solid';
    }
  }
  if ('effects' in n) p.effect = (await styleName(n.effectStyleId)) || effects(n.effects);
  if (n.type === 'TEXT') {
    const segs = n.getStyledTextSegments(['textStyleId', 'fillStyleId', 'fills']);
    const ts = [], fs = [];
    for (const s of segs) {
      const t = (await styleName(s.textStyleId)) || 'NO TEXT STYLE';
      const f = (await styleName(s.fillStyleId)) || 'raw ' + paints(s.fills);
      if (!ts.includes(t)) ts.push(t);
      if (!fs.includes(f)) fs.push(f);
    }
    p.textStyle = ts.join(' | '); p.textFill = fs.join(' | ');
    p.alignH = n.textAlignHorizontal; p.alignV = n.textAlignVertical; p.resize = n.textAutoResize;
    p.case = n.textCase === figma.mixed ? 'mixed' : n.textCase;
    p.decoration = n.textDecoration === figma.mixed ? 'mixed' : n.textDecoration;
    p.paraSpacing = r2(n.paragraphSpacing); p.maxLines = n.maxLines; p.truncation = n.textTruncation;
    if (typeof n.textStyleId === 'string' && n.textStyleId) {
      const st = await figma.getStyleByIdAsync(n.textStyleId);
      if (st) {
        const o = [];
        if (n.fontSize !== figma.mixed && r2(n.fontSize) !== r2(st.fontSize)) o.push('size ' + r2(n.fontSize) + ' vs ' + r2(st.fontSize));
        if (n.fontName !== figma.mixed && (n.fontName.family !== st.fontName.family || n.fontName.style !== st.fontName.style)) o.push('font ' + n.fontName.family + ' ' + n.fontName.style);
        if (n.lineHeight !== figma.mixed && JSON.stringify(n.lineHeight) !== JSON.stringify(st.lineHeight)) o.push('line height');
        if (n.letterSpacing !== figma.mixed && JSON.stringify(n.letterSpacing) !== JSON.stringify(st.letterSpacing)) o.push('letter spacing');
        p.styleOverrides = o.join(', ') || 'none';
      }
    }
  }
  return p;
}

// Layers by path: name plus position among same-named siblings. A Glyph's contents are the page's own drawing: not indexed.
async function index(root, depth) {
  const map = new Map();
  const walk = async (n, path, d) => {
    map.set(path, n);
    if (d >= depth || !('children' in n) || n.name === 'Glyph') return;
    const seen = {};
    for (const c of n.children) { seen[c.name] = (seen[c.name] || 0) + 1; await walk(c, path + '/' + c.name + '[' + seen[c.name] + ']', d + 1); }
  };
  await walk(root, '', 0);
  return map;
}
function refPathFor(path, refMap) {
  if (path === '') return { path: '', repeat: false };
  const segs = path.slice(1).split('/');
  let cur = '', repeat = false;
  for (const seg of segs) {
    const m = seg.match(/^(.*)\[(\d+)\]$/);
    const name = m[1]; let i = +m[2];
    let cand = cur + '/' + name + '[' + i + ']';
    if (!refMap.has(cand)) {
      while (i > 1 && !refMap.has(cur + '/' + name + '[' + i + ']')) i--;
      cand = cur + '/' + name + '[' + i + ']';
      if (!refMap.has(cand)) return null;
      repeat = true;
    }
    cur = cand;
  }
  return { path: cur, repeat };
}

async function spec(build, ref) {
  const bMap = await index(build, CONFIG.depth), rMap = await index(ref, CONFIG.depth);
  const diffs = [], extra = [], usedRef = new Set(), tabletExpected = [];
  // A Tablet is compared with its Mobile parts. Widths, wraps and row direction set by Page Translation › Tablet
  // are expected there: they are listed apart (tabletExpected) and checked by fit › tablet, not counted as differences.
  const TABLET_KEYS = ['sizingH', 'sizingV', 'width', 'height', 'minW', 'maxW', 'minH', 'maxH', 'layout', 'wrap', 'gap2', 'alignMain', 'alignCross'];
  for (const [path, b] of bMap) {
    const m = refPathFor(path, rMap);
    if (!m) { extra.push({ path: path || '(root)', id: b.id, type: b.type }); continue; }
    usedRef.add(m.path);
    const pb = await props(b), pr = await props(rMap.get(m.path));
    if (path === '') for (const k of ['sizingH', 'sizingV', 'positioning', 'x', 'y']) { delete pb[k]; delete pr[k]; } // the root sits in a different parent
    for (const k of new Set([...Object.keys(pb), ...Object.keys(pr)])) {
      if (String(pb[k]) === String(pr[k])) continue;
      const row = { path: path || '(root)', id: b.id, refId: rMap.get(m.path).id, prop: k, build: pb[k], ref: pr[k], repeat: m.repeat || undefined };
      if (CONFIG.device === 'tablet' && TABLET_KEYS.includes(k)) tabletExpected.push(row); else diffs.push(row);
    }
  }
  const missing = [...rMap.keys()].filter(p => !usedRef.has(p)).map(p => ({ path: p, refId: rMap.get(p).id, type: rMap.get(p).type }));
  const res = { level: CONFIG.level, layersBuild: bMap.size, layersRef: rMap.size, differences: diffs.length, diffs: diffs.slice(0, CONFIG.limit), extra: extra.slice(0, CONFIG.limit), missing: missing.slice(0, CONFIG.limit) };
  if (CONFIG.device === 'tablet') { res.tabletExpectedCount = tabletExpected.length; res.tabletExpected = tabletExpected.slice(0, CONFIG.limit); }
  return res;
}

function lineHeightPx(n) {
  if (n.lineHeight === figma.mixed || n.fontSize === figma.mixed) return null;
  if (n.lineHeight.unit === 'PIXELS') return n.lineHeight.value;
  if (n.lineHeight.unit === 'PERCENT') return n.fontSize * n.lineHeight.value / 100;
  return n.fontSize * 1.2;
}
async function fit(root) {
  const out = { overflow: [], text: [], alignment: [], fractions: [], hygiene: [], icons: [], iconLinesInfo: [] };
  if (CONFIG.device === 'tablet') { out.tablet = []; out.tablet991Info = []; }
  const abs = n => n.absoluteBoundingBox || { x: 0, y: 0, width: n.width, height: n.height };
  const lines = n => { const lh = lineHeightPx(n); return lh ? Math.max(1, Math.round(n.height / lh)) : null; };
  const all = [];
  const walk = (n, hidden) => { const h = hidden || !n.visible; all.push({ n, hidden: h }); if ('children' in n && n.type !== 'INSTANCE') n.children.forEach(c => walk(c, h)); };
  walk(root, false);
  for (const { n, hidden } of all) {
    // hygiene (hidden layers included)
    for (const k of ['fillStyleId', 'strokeStyleId', 'effectStyleId', 'textStyleId']) {
      if (k in n && typeof n[k] === 'string' && n[k]) { const s = await styleName(n[k]); if (s.startsWith('FROM ANOTHER FILE')) out.hygiene.push({ id: n.id, name: n.name, issue: s }); }
    }
    if (n.boundVariables && Object.keys(n.boundVariables).length) out.hygiene.push({ id: n.id, name: n.name, issue: 'variables bound: ' + Object.keys(n.boundVariables).join(', ') });
    if (isAL(n) && n.strokesIncludedInLayout) out.hygiene.push({ id: n.id, name: n.name, issue: 'strokes counted in layout' });
    if (n.type === 'INSTANCE') {
      const mc = await n.getMainComponentAsync();
      const nm = mc ? (mc.parent && mc.parent.type === 'COMPONENT_SET' ? mc.parent.name : mc.name) : '';
      out.hygiene.push({ id: n.id, name: n.name, issue: 'linked instance of ' + nm + ' (nothing stays linked; icons are rebuilt)' });
    }
    if (n.type === 'TEXT' && !n.textStyleId) out.hygiene.push({ id: n.id, name: n.name, issue: 'text without a text style' + (hidden ? ' (hidden)' : '') });
    if ('fills' in n && n.fills !== figma.mixed && n.fills.some(p => p.visible !== false) && !n.fillStyleId && n.type !== 'TEXT' && !/VECTOR|BOOLEAN_OPERATION|STAR|POLYGON/.test(n.type)) out.hygiene.push({ id: n.id, name: n.name, issue: 'raw fill ' + paints(n.fills) + (hidden ? ' (hidden)' : '') });
    if (hidden) continue;
    // fractions on set sizes
    const fw = sizingH(n) === 'FIXED' && n.type !== 'TEXT' && Math.abs(n.width - Math.round(n.width)) > 0.01;
    const fh = sizingV(n) === 'FIXED' && n.type !== 'TEXT' && Math.abs(n.height - Math.round(n.height)) > 0.01;
    if ((fw || fh) && /FRAME|RECTANGLE|GROUP/.test(n.type)) out.fractions.push({ id: n.id, name: n.name, size: r2(n.width) + ' × ' + r2(n.height) });
    // content box: measured by where each child actually sits (a "space between" row ignores its gap setting,
    // so adding widths and gaps gives false overflows). A clipping parent hides its overflow, so it is skipped.
    if (isAL(n) && n.children.length) {
      if (!n.clipsContent) {
        const kids = n.children.filter(c => c.visible && c.layoutPositioning !== 'ABSOLUTE');
        const left = n.paddingLeft - 0.5, right = n.width - n.paddingRight + 0.5;
        kids.forEach(c => { if (c.x < left || c.x + c.width > right) out.overflow.push({ id: c.id, name: c.name, issue: 'past its parent\'s content box', spans: r2(c.x) + '–' + r2(c.x + c.width), box: r2(n.paddingLeft) + '–' + r2(n.width - n.paddingRight), parent: n.name }); });
      }
    } else if ('children' in n && n.type !== 'INSTANCE' && n.type !== 'GROUP' && !n.clipsContent) {
      n.children.filter(c => c.visible).forEach(c => { if (c.x < -0.5 || c.y < -0.5 || c.x + c.width > n.width + 0.5 || c.y + c.height > n.height + 0.5) out.overflow.push({ id: c.id, name: c.name, issue: 'outside its parent, not clipped', parent: n.name }); });
    }
    // icons: a plain Glyph frame that clips; the drawing sized by the 10% rule against the locked drawing size for the
    // slot, centred, inside the Glyph (Iconography › Size · the 10% rule; Changes · Layer 1 › 12). Only an Icon's Glyph
    // (inside a Render SVG Icon): badge icons and logos also have layers named Glyph.
    if (n.name === 'Glyph' && (n.type === 'FRAME' || n.type === 'GROUP') && n.parent && n.parent.name === 'Render SVG Icon') {
      const issues = [];
      if (n.type !== 'FRAME') issues.push('Glyph is a group, not a frame');
      else { if (isAL(n)) issues.push('Glyph has auto layout'); if (!n.clipsContent) issues.push('Glyph does not clip'); }
      if (![24, 30, 48].includes(Math.round(n.width)) || Math.abs(n.width - n.height) > 0.01) issues.push('Glyph is ' + r2(n.width) + ' × ' + r2(n.height) + ' (component sizes: 30, 24, 48)');
      const lines = new Set();
      const b0 = n.absoluteBoundingBox; let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      // shapes under a mask count only as far as the mask shows them
      const maskBox = l => { for (let a = l.parent; a && a !== n; a = a.parent) { const m = 'children' in a ? a.children.find(c => c.isMask) : null; if (m && m !== l) return m.absoluteBoundingBox; } return null; };
      const inMask = l => { for (let a = l; a && a !== n; a = a.parent) if (a.isMask) return true; return false; };
      n.findAll(l => (!('children' in l) || l.type === 'BOOLEAN_OPERATION') && l.visible && !inMask(l) && l.name !== 'Bounding box').forEach(l => { let b = l.absoluteBoundingBox; if (!b) return; const m = maskBox(l); if (m) { const bx = Math.max(b.x, m.x), by = Math.max(b.y, m.y), bx1 = Math.min(b.x + b.width, m.x + m.width), by1 = Math.min(b.y + b.height, m.y + m.height); if (bx1 <= bx || by1 <= by) return; b = { x: bx, y: by, width: bx1 - bx, height: by1 - by }; } x0 = Math.min(x0, b.x - b0.x); y0 = Math.min(y0, b.y - b0.y); x1 = Math.max(x1, b.x + b.width - b0.x); y1 = Math.max(y1, b.y + b.height - b0.y); if ('strokes' in l && l.strokes.some(p => p.visible !== false) && typeof l.strokeWeight === 'number' && l.strokeWeight > 0) lines.add(r2(l.strokeWeight)); });
      if (x0 < 1e9) {
        const W = x1 - x0, H = y1 - y0;
        if (x0 < -0.05 || y0 < -0.05 || x1 > n.width + 0.05 || y1 > n.height + 0.05) issues.push('drawing runs past the Glyph');
        if (Math.abs(x0 - (n.width - x1)) > 1.01 || Math.abs(y0 - (n.height - y1)) > 1.01) issues.push('drawing not centred');
        const LOCKED = { 30: 21.25, 24: 17, 48: 34 }, T = LOCKED[Math.round(n.width)], side = Math.max(W, H);
        if (T && Math.abs(side - T) / T > 0.10) issues.push('drawing ' + r2(side) + ' is ' + Math.round(Math.abs(side - T) / T * 100) + '% off the locked size ' + T + ': scale it evenly to ' + T);
        if (lines.size) out.iconLinesInfo.push({ id: n.id, icon: n.parent.id, drawing: r2(side), lineWeights: [...lines] }); // info, not an issue: for the line-weight question
      }
      if (issues.length) out.icons.push({ id: n.id, icon: n.parent ? n.parent.name : '', issue: issues.join('; ') });
    }
    // text
    if (n.type === 'TEXT') {
      const t = n.characters, words = t.trim().split(/\s+/).filter(Boolean).length, l = lines(n);
      if (BREAK.test(t)) out.text.push({ id: n.id, name: n.name, issue: 'forced line break' + (CONFIG.device !== 'desktop' ? ' (remove on Mobile and Tablet)' : ''), text: t.slice(0, 80) });
      if (SPACE_BREAK.test(t)) out.text.push({ id: n.id, name: n.name, issue: 'space before a line break or at the end', text: t.slice(0, 80) });
      if (/ {2,}/.test(t)) out.text.push({ id: n.id, name: n.name, issue: 'double space', text: t.slice(0, 80) });
      if (l && words > 1 && l >= words) out.text.push({ id: n.id, name: n.name, issue: 'one word per line (' + l + ' lines, ' + words + ' words)', text: t.slice(0, 80) });
      if (n.textAutoResize === 'NONE' && l && lineHeightPx(n) && n.height + 0.5 < l * lineHeightPx(n)) out.text.push({ id: n.id, name: n.name, issue: 'fixed height may cut the text' });
    }
    // side by side: same-named siblings in a row must line up
    if (isAL(n) && (n.layoutMode === 'HORIZONTAL' || n.layoutWrap === 'WRAP')) {
      const groups = {};
      n.children.filter(c => c.visible).forEach(c => { (groups[c.name] = groups[c.name] || []).push(c); });
      for (const name in groups) {
        const g = groups[name]; if (g.length < 2) continue;
        const rows = {};
        g.forEach(c => { const k = Math.round(abs(c).y); (rows[k] = rows[k] || []).push(c); });
        for (const k in rows) {
          const row = rows[k]; if (row.length < 2) continue;
          const maps = [];
          for (const c of row) maps.push(await index(c, 99));
          const base = maps[0], baseAbs = abs(row[0]);
          for (const [path, bn] of base) {
            if (!path || !bn.visible) continue;
            const by = abs(bn).y - baseAbs.y;
            row.slice(1).forEach((c, i) => {
              const other = maps[i + 1].get(path);
              if (!other || !other.visible) return;
              const oy = abs(other).y - abs(c).y;
              if (Math.abs(oy - by) > 0.5) out.alignment.push({ row: n.name, layer: path.slice(1), first: bn.id, other: other.id, yFirst: r2(by), yOther: r2(oy) });
              if (bn.type === 'TEXT' && other.type === 'TEXT') { const a = lines(bn), b = lines(other); if (a && b && a !== b) out.alignment.push({ row: n.name, layer: path.slice(1), first: bn.id, other: other.id, issue: 'lines differ: ' + a + ' vs ' + b }); }
            });
          }
          if (new Set(row.map(c => r2(c.height))).size > 1) out.alignment.push({ row: n.name, issue: 'cards differ in height', heights: row.map(c => r2(c.height)).join(' / ') });
        }
      }
    }
  }
  if (CONFIG.device === 'tablet') await tabletRules(root, all, out);
  const counts = {}; for (const k in out) { counts[k] = out[k].length; out[k] = out[k].slice(0, CONFIG.limit); }
  return { counts, ...out };
}

// Page Translation › Tablet (1347:5954). Each item names the rule it breaks. Read-only, like the rest of this file.
// Names are the library layer names, as on the locked tablets (Tech Page › Final · v0.40: 1347:4435, 1347:5129).
async function tabletRules(root, all, out) {
  const add = (rule, n, issue) => out.tablet.push({ rule, id: n.id, name: n.name, issue });
  const near = (a, b) => typeof a === 'number' && Math.abs(a - b) < 0.5;
  const vis = all.filter(x => !x.hidden).map(x => x.n);
  const MAX640 = ['Section Header', 'Hero Text Group', 'Infographic Card', 'SVG Infographic', 'FAQ Item', 'Header Text', 'Ticker Bar Content'];
  const NOT_CARDS = ['Infographic Card'];
  const isSection = n => /^(Vertical Segment|Hero Section)/.test(n.name);
  const cappedAbove = n => { for (let p = n.parent; p && p !== root.parent; p = p.parent) if (p.maxWidth && p.maxWidth <= 640) return true; return false; };
  // 1 · Source: the page frame is 768 wide
  if (root.parent && /PAGE|SECTION/.test(root.parent.type) && /Tablet/.test(root.name) && !near(root.width, 768)) add('1 · Source', root, 'frame is ' + r2(root.width) + ' wide, not 768');
  for (const n of vis) {
    const sh = sizingH(n);
    // 2 · Type: Mobile text styles only
    if (n.type === 'TEXT' && typeof n.textStyleId === 'string' && n.textStyleId) { const st = await styleName(n.textStyleId); if (/\/D\//.test(st)) add('2 · Type and parts', n, 'Desktop text style ' + st + ' (use the /M/ style)'); }
    // 4 · Margins: segments and the hero keep sides 24
    if (isSection(n) && isAL(n) && (n.paddingLeft !== 24 || n.paddingRight !== 24)) add('4 · Margins', n, 'sides ' + n.paddingLeft + ' / ' + n.paddingRight + ', not 24');
    // 5 · Max widths: Fill with a max width of 640, never a fixed 640 or 520
    if (MAX640.includes(n.name) && n.type !== 'TEXT' && isAL(n.parent) && !cappedAbove(n) && (sh !== 'FILL' || n.maxWidth !== 640)) add('5 · Max widths', n, 'should Fill with max width 640 (now ' + sh + ', max ' + n.maxWidth + ')');
    if (sh === 'FIXED' && isAL(n.parent) && (near(n.width, 640) || near(n.width, 520)) && n.name !== 'Gradient Film') add('5 · Max widths', n, 'fixed ' + r2(n.width) + ': Fill with a max width instead');
    if (n !== root && 'maxWidth' in n && n.maxWidth && sh !== 'FILL' && n.type !== 'TEXT') add('5 · Max widths', n, 'max width ' + n.maxWidth + ' set but the layer is ' + sh + ', not Fill');
    // 6 · Card grids: cards Fill, min 342, max 520; Stat Cards and Short Card Grid wrap; other card rows one per row; hero stats 160–240
    if (n.type === 'FRAME' && / Card$/.test(n.name) && !NOT_CARDS.includes(n.name) && isAL(n.parent) && !/ Card$/.test(n.parent.name) && (sh !== 'FILL' || n.minWidth !== 342 || n.maxWidth !== 520)) add('6 · Card grids', n, 'card should Fill, min 342, max 520 (now ' + sh + ', ' + n.minWidth + ' – ' + n.maxWidth + ')');
    if (n.name === 'Stat Frame' && isAL(n.parent) && (sh !== 'FILL' || n.minWidth !== 160 || n.maxWidth !== 240)) add('6 · Card grids', n, 'hero stat should Fill, min 160, max 240 (now ' + sh + ', ' + n.minWidth + ' – ' + n.maxWidth + ')');
    if (['Stat Cards', 'Short Card Grid', 'Stats'].includes(n.name) && isAL(n) && n.layoutWrap !== 'WRAP') add('6 · Card grids', n, 'should be a horizontal wrap row');
    if (isAL(n) && n.layoutMode === 'HORIZONTAL' && n.layoutWrap !== 'WRAP' && n.children.filter(c => c.visible && / Card$/.test(c.name)).length > 1) add('6 · Card grids', n, 'cards side by side: stack one per row (Stat Cards and Integration wrap)');
    // 7 · Buttons: a pair sits side by side, horizontal, wrap, gap 16
    if (isAL(n) && n.children.filter(c => c.visible && c.name === 'Button').length > 1 && (n.layoutMode !== 'HORIZONTAL' || n.layoutWrap !== 'WRAP' || n.itemSpacing !== 16)) add('7 · Buttons', n, 'button pair should be horizontal, wrap, gap 16 (now ' + n.layoutMode + ', ' + n.layoutWrap + ', gap ' + r2(n.itemSpacing) + ')');
    // 9 · Min heights: none carried over from Mobile
    if ('minHeight' in n && n.minHeight) add('9 · Min heights', n, 'min height ' + n.minHeight);
    // 10 · Sub Footer in one row
    if (n.name === 'Sub Footer' && 'children' in n) { const a = n.findOne(c => c.name === 'Logo Row'), b = n.findOne(c => c.name === 'Contact Row'); if (a && b && Math.abs(a.absoluteBoundingBox.y - b.absoluteBoundingBox.y) > 0.5) add('10 · Sub Footer and Footer', n, 'Logo Row and Contact Row are not in one row'); }
    // 12 · Alignment: Polly Dark centred, Polly Luminous left
    if (CONFIG.theme && isSection(n) && isAL(n) && n.layoutMode === 'VERTICAL') { const want = CONFIG.theme === 'dark' ? 'CENTER' : 'MIN'; if (n.counterAxisAlignItems !== want) add('12 · Alignment', n, 'section aligned ' + n.counterAxisAlignItems + ', ' + CONFIG.theme + ' is ' + want); }
    // At 991 (Webflow's widest tablet) the content is 943: a long text with no max width above it runs that wide
    if (n.type === 'TEXT' && sh === 'FILL' && n.width > 600) { let p = n.parent, capped = false; while (p && p !== root.parent) { if (p.maxWidth) { capped = true; break; } p = p.parent; } if (!capped) out.tablet991Info.push({ id: n.id, name: n.name, issue: 'no max width above it: runs up to 943 wide at 991' }); }
  }
}

function texts(root) {
  const out = [];
  const walk = n => { if (!n.visible) return; if (n.type === 'TEXT') { const t = n.characters.replace(/\s+/g, ' ').trim(); if (t) out.push({ id: n.id, t }); } if ('children' in n) n.children.forEach(walk); };
  walk(root);
  return out;
}
function copy(original, build) {
  const o = texts(original), b = texts(build), used = new Set(), missing = [], caseChanged = [], order = [];
  let last = -1;
  for (const x of o) {
    let j = b.findIndex((y, k) => !used.has(k) && y.t === x.t), kind = 'same';
    if (j < 0) { j = b.findIndex((y, k) => !used.has(k) && y.t.toLowerCase() === x.t.toLowerCase()); kind = 'case'; }
    if (j < 0) { missing.push({ id: x.id, text: x.t.slice(0, 100) }); continue; }
    used.add(j);
    if (kind === 'case') caseChanged.push({ original: x.t.slice(0, 80), build: b[j].t.slice(0, 80), id: b[j].id });
    if (j < last) order.push({ text: x.t.slice(0, 60), id: b[j].id });
    last = Math.max(last, j);
  }
  const added = b.filter((y, k) => !used.has(k)).map(y => ({ id: y.id, text: y.t.slice(0, 100) }));
  return { textsOriginal: o.length, textsBuild: b.length, missing: missing.slice(0, CONFIG.limit), added: added.slice(0, CONFIG.limit), caseChanged: caseChanged.slice(0, CONFIG.limit), orderChanged: order.slice(0, CONFIG.limit) };
}

const build = await figma.getNodeByIdAsync(CONFIG.build);
if (!build) return { error: 'build node not found: ' + CONFIG.build };
let page = build; while (page.type !== 'PAGE') page = page.parent;
await figma.setCurrentPageAsync(page);
const result = { build: build.name + ' (' + build.id + ')' };
if (CONFIG.mode === 'spec' || CONFIG.mode === 'all') {
  const ref = await figma.getNodeByIdAsync(CONFIG.ref);
  result.spec = ref ? await spec(build, ref) : { error: 'reference not found: ' + CONFIG.ref };
  if (ref) result.ref = ref.name + ' (' + ref.id + ')';
}
if (CONFIG.mode === 'fit' || CONFIG.mode === 'all') result.fit = await fit(build);
if ((CONFIG.mode === 'copy' || CONFIG.mode === 'all') && CONFIG.original && !CONFIG.original.startsWith('{{')) {
  const orig = await figma.getNodeByIdAsync(CONFIG.original);
  result.copy = orig ? copy(orig, build) : { error: 'original not found: ' + CONFIG.original };
}
return result;
