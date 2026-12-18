---
name: luminous-infographics
description: Elucidata's Polly Luminous infographic skill. Use only to make, restyle or check one infographic (a flow, funnel, hub, stack, network, before/after, project run, cycle, swimlane or record anatomy) for the website in Polly Luminous colours, or when someone says "make an infographic", "turn this into an infographic", "which infographic type". Not for whole pages, sections that are not infographics, components or page translation (use page-translation for those).
---

<!--
Polly Luminous Infographics
Created by Akash Gupta · akash.gupta@elucidata.io · 96819 88824
The infographic system in it (types, rules, spec format, renderer, examples) is built by Abhishek Sinha · abhishek.sinha@elucidata.io
See NOTICE. This header must stay in this file and in any skill made from it.
-->

# Polly Luminous Infographics

This skill, by Akash Gupta, governs infographics and nothing else. The infographic system in it is built by Abhishek Sinha (from his p-lumi skill) and is used as he built it, with one change: every colour is a Polly Luminous paint style from the Website Design Library. You don't draw: pick a type, write a short YAML spec, render it, fix every warning. The renderer owns layout, colour, type, icons and the tablet and phone reflow.

## Scope
- **In:** deciding whether a section is an infographic, choosing its type, writing the spec, rendering it at 1440 / 768 / 390, and, when asked, bringing it into Figma with linked Luminous styles.
- **Out:** whole pages, other sections, components, Polly Dark, page translation. Send those to the page-translation skill. If a page translation reaches an infographic, that skill decides the page; this one makes the graphic.

## 1 · Is it an infographic?

| The work | Rule |
|---|---|
| **Converting a page** (legacy, Figma frame, URL, doc) | Only what is already an infographic in the source becomes one. Text stays text: never turn a list, a card row or a paragraph into a diagram. A source graphic that carries content (stages, a funnel, quantities, a flow, a hierarchy) **is** an infographic even when drawn as 3D, glass or glow: restyle it flat and light, never drop it. |
| **A new infographic idea for an existing page** | A proposal, not a change. Show it at 1440 / 768 / 390 beside the text it would replace; build it only after the designer approves. |
| **A new page from scratch** | Only a complicated process or architecture that reads as verbose in text. Rank the candidates and keep the top two: **at most two per new page**. List the dropped ones in the report. |

Never an infographic: a short list of options, a set of features, two or three facts, anything a ruled list or a table says as clearly. A converted page keeps every infographic its source had.

## 2 · Pick the type and write the spec
Pick the type by the question the graphic answers, within its limits (`references/types.md`). Start from the worked example in `assets/specs/<type>.yaml` and save the spec as `assets/specs/<name>.yaml`. Over a limit: split into two graphics or cut. Never squeeze.

## 3 · Colour
Colour comes from each item's `kind`, never chosen by hand: `public` Cyan, `proprietary` Pink, `polly` Purple, `outcome` Orange, `method` Blue, `expert` Green, `entity` Neutral. Text is always Neutral/950. The full map to Luminous style names is in `references/colours.md`.

Never create a colour, paint style or effect style. If something needs a colour the library doesn't have, ask the library owner.

## 4 · Render and check
1. From `assets/`, run `python3 -m http.server 8765` and open `http://localhost:8765/render.html?spec=<name>&still=1`. Or copy `render.html` and replace `__SPEC__` with the YAML.
2. Fix every warning under the figure (`window.__checks`) until it reads "passes all checks".
3. Look at it at 1440, 768 and 390 wide. Tablet and phone redraw the same parts top to bottom; never hide or shrink them.
4. `assets/specimen.html` shows every type at desktop and phone, with its spec.

## 5 · Into Figma (only when asked)
Ask before any Figma write, and say where it will go. The library is the work file.
1. For each width (1440, 768, 390), use "Download SVG" under the figure.
2. Run `python3 -I scripts/svg_for_figma.py <downloaded.svg> <ready.svg>`. It turns icon glyphs and product marks into vectors and lists any colour that has no Luminous style.
3. With `use_figma`, place it with `figma.createNodeFromSvg(<ready.svg text>)` where the user asked, named `<Name> · Desktop` / `· Tablet` / `· Mobile`.
4. Run `scripts/link-luminous-styles.js` on each one (set `ROOT_ID`). Every solid fill and stroke gets linked to its Luminous style. It creates nothing and returns what it could not link.
5. Make the three one component set with a `Breakpoint` property (Desktop / Tablet / Mobile).
6. Check a screenshot against the render, especially arrowheads, shadows and glows, which SVG import can change.

## 6 · Placing it on a page
The graphic sits under the section's own eyebrow and title. Place only the figure: not the renderer's kicker, title or summary. Keep the legend only when colour carries meaning the copy doesn't. No caption under it.

## 7 · Report
End with:
- the type and why;
- warnings fixed;
- widths checked;
- anything cut or split;
- dropped candidates on a new page;
- in Figma, the node ids and what stayed unlinked (`references/colours.md` › Not a Luminous style).

## Files
| File | What it holds |
|---|---|
| `references/types.md` | The ten types and their limits, spec fields, icons, breakpoints |
| `references/colours.md` | Kind → Luminous style map, other parts, values with no style |
| `assets/render.html` | The renderer (ten types; loads fonts and js-yaml from the web) |
| `assets/specs/*.yaml` | One worked example per type |
| `assets/specimen.html` | Every type at desktop and phone |
| `assets/marks.json` | Icon glyph and product mark paths, used by `svg_for_figma.py` |
| `assets/luminous-colours.json` | Hex → Luminous style name |
| `scripts/svg_for_figma.py` | Makes a rendered SVG ready for Figma |
| `scripts/link-luminous-styles.js` | Links fills and strokes to Luminous styles in Figma |
