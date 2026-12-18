"""Make a rendered infographic SVG ready for Figma.

Usage:
  python3 -I svg_for_figma.py <in.svg or saved render page .html> <out.svg>

What it does (standard library only):
  1. If given a saved render page, takes the figure's SVG out of it.
  2. Icon-font glyphs (<text font-family="PDS-Icon-Font-20">) become vector paths,
     so Figma doesn't need the icon font.
  3. Product marks (<use href="#p-...">) are drawn inline, because the symbols
     live in the render page, not in the exported SVG.
  4. Drops the draw-in animation leftovers (class, --l style).
  5. Lists every colour in the result against the Luminous paint styles and
     prints the ones that have no style.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MARKS = json.load(open(os.path.join(HERE, '..', 'assets', 'marks.json')))
COLOURS = json.load(open(os.path.join(HERE, '..', 'assets', 'luminous-colours.json')))

src, dst = sys.argv[1], sys.argv[2]
text = open(src, encoding='utf-8').read()
m = re.search(r'<div class="stage[^"]*"[^>]*>\s*(<svg.*?</svg>)', text, re.S)
svg = m.group(1) if m else re.search(r'<svg.*</svg>', text, re.S).group(0)
if 'xmlns=' not in svg[:200]:
    svg = svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)

upm = MARKS['font']['upm']

def attr(tag, name, default=None):
    a = re.search(r'\s%s="([^"]*)"' % re.escape(name), tag)
    return a.group(1) if a else default

def glyph(m):
    tag, ch = m.group(1), m.group(2)
    ch = html.unescape(ch)
    if not ch:
        return ''
    g = MARKS['glyphs'].get('%04X' % ord(ch[0]))
    if not g:
        return m.group(0)
    x, y = float(attr(tag, 'x', 0)), float(attr(tag, 'y', 0))
    size, fill = float(attr(tag, 'font-size', 16)), attr(tag, 'fill', '#1B1726')
    s = size / upm
    tx, ty = x - g['w'] * s / 2, y - upm * s / 2   # text-anchor middle, central baseline
    return (f'<g data-name="icon" transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f})">'
            f'<path d="{g["d"]}" fill="{fill}"/></g>')

svg, n_icons = re.subn(r'(<text[^>]*font-family="PDS-Icon-Font-20"[^>]*>)(.*?)</text>', glyph, svg, flags=re.S)

def product(m):
    tag = m.group(0)
    pid = (attr(tag, 'href') or attr(tag, 'xlink:href') or '').lstrip('#')
    p = MARKS['products'].get(pid)
    if not p:
        return tag
    x, y = float(attr(tag, 'x', 0)), float(attr(tag, 'y', 0))
    w, h = float(attr(tag, 'width', 24)), float(attr(tag, 'height', 24))
    colour = re.search(r'color:\s*([^;"]+)', attr(tag, 'style', '') or '')
    colour = colour.group(1).strip() if colour else '#1B1726'
    vx, vy, vw, vh = [float(v) for v in p['viewBox'].split()]
    s = min(w / vw, h / vh)
    ox, oy = x + (w - vw * s) / 2 - vx * s, y + (h - vh * s) / 2 - vy * s
    inner = p['inner'].replace('currentColor', colour)
    return f'<g data-name="{pid[2:]}" transform="translate({ox:.2f} {oy:.2f}) scale({s:.5f})">{inner}</g>'

svg, n_products = re.subn(r'<use\b[^>]*href="#p-[\w-]+"[^>]*/?>(?:</use>)?', product, svg)

svg = re.sub(r'\sclass="(?:draw|hv)[^"]*"', '', svg)
svg = re.sub(r'\sstyle="--l:\d+"', '', svg)

open(dst, 'w', encoding='utf-8').write(svg)

found = {}
for c in re.findall(r'(?:fill|stroke|stop-color|flood-color)="(#[0-9A-Fa-f]{3,6}|rgba?\([^)]*\))"', svg):
    c = c.upper()
    c = '#FFFFFF' if c == '#FFF' else c
    found[c] = found.get(c, 0) + 1
left_icons = len(re.findall(r'PDS-Icon-Font-20', svg))
print(f'{os.path.basename(dst)}: icons drawn {n_icons}, product marks drawn {n_products}, icon text left {left_icons}')
off = {c: n for c, n in found.items() if c not in COLOURS}
print(f'  colours {len(found)}, on a Luminous style {len(found) - len(off)}, no style {len(off)}')
for c, n in sorted(off.items(), key=lambda x: -x[1]):
    print(f'    no style: {c} x{n}')
