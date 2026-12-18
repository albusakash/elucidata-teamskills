// Run with use_figma in the Website Design Library (GjQ0GACt0AmHOhoReHivcN).
// Links every solid fill and stroke under ROOT_ID to its Luminous paint style,
// by exact hex + opacity. Creates nothing. Returns what it could not link.
// Set ROOT_ID to the imported infographic's node id before running.
const ROOT_ID = 'ROOT_ID';

const root = await figma.getNodeByIdAsync(ROOT_ID);
if (!root) throw new Error('Root node not found: ' + ROOT_ID);
const hex = c => '#' + [c.r, c.g, c.b].map(v => Math.round(v * 255).toString(16).padStart(2, '0')).join('').toUpperCase();
const key = p => hex(p.color) + (p.opacity !== undefined && p.opacity < 0.995 ? '@' + Math.round(p.opacity * 100) : '');

const byKey = {};
for (const s of await figma.getLocalPaintStylesAsync()) {
  if (!s.name.startsWith('Luminous/') || /Mobile/i.test(s.name)) continue;
  const p = s.paints[0];
  if (p && p.type === 'SOLID' && s.paints.length === 1) byKey[key(p)] ||= s;
}

const linked = { fill: 0, stroke: 0 }, unlinked = {};
const nodes = [root, ...('findAll' in root ? root.findAll(() => true) : [])];
for (const n of nodes) {
  for (const prop of ['fills', 'strokes']) {
    if (!(prop in n) || n[prop] === figma.mixed || !n[prop].length) continue;
    const paints = n[prop];
    if (paints.length !== 1 || paints[0].type !== 'SOLID') {
      for (const p of paints) if (p.type !== 'SOLID') unlinked[p.type] = (unlinked[p.type] || 0) + 1;
      continue;
    }
    const style = byKey[key(paints[0])];
    if (!style) { const k = key(paints[0]); unlinked[k] = (unlinked[k] || 0) + 1; continue; }
    if (prop === 'fills') { await n.setFillStyleIdAsync(style.id); linked.fill++; }
    else { await n.setStrokeStyleIdAsync(style.id); linked.stroke++; }
  }
  if ('layoutMode' in n && n.layoutMode !== 'NONE') n.strokesIncludedInLayout = false;
}
return { root: root.id, linked, unlinked };
