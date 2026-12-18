<!-- Part of Elucidata's Website Library Correction and Translation Skill · Created by Akash Gupta · © 2026 Akash Gupta. See NOTICE. -->

# Checklist · Build and check one section

Pull this up for every section of every build, and whenever a part is checked on its own. Work down it in order; don't skip a line because the section looks simple. The source map from the first pass says which parts, format and example each section uses.

## 1 · Before building: get the sources
- [ ] **Format** for this theme and device: the Organisms Hero or Contact copy, or the segment type and its values from the Organisms frame (fill, stroke, padding, header → content gap, alignment). Frame and text disagree → the frame wins, `⚑ For Akash`.
- [ ] **Must parts**, each in its variant: component set and variant node id (Theme, Size, State, Tone, Device, options such as Arrow Button = No), from the Parts index.
- [ ] **Example** section, if one fits: how the parts sit inside the format. A guide only; never take a part from it.
- [ ] **Card grid:** how many cards, and how many columns (Organisms › Card grids). A count that doesn't fit was asked in the first pass.
- [ ] **Content** from the content source: every text, icon, image, in order, and the decisions approved for this section.

## 2 · Build
- [ ] Clone the Format into the frame; detach every linked instance inside it. Nothing stays linked.
- [ ] Clone each Must part from its component variant, detach it, keep its names. Never rebuild a part by hand, never take it from an Example.
- [ ] Lay the parts out as the Example and the card grid say.
- [ ] Pour in the content: texts by slot (the text style stays), icons rebuilt from the Icon component with the page's own drawing in the Glyph (10% rule against the locked drawing size 21.25 / 17 / 34: within 10% kept, more than 10% off scaled evenly to it; centred as on the locked pages; a scaled drawing with lines keeps its lines scaled and its line weight stays open until the user chooses after the reviews; the variant's glyph colour; product marks copied from Iconography and detached), images. Duplicate a card from the same row for extra cards.
- [ ] Change nothing else: no sizes, styles, paddings, gaps or colours by hand. If the content doesn't fit, it goes in the report.
- [ ] Luminous builds: note for the notes card each card group's bloom order (Purple, Cyan, Pink, Orange by place; a lone card and every Solution Card Purple), each Resource Card's Badge tone, each Highlight Icon Card's top-line colour (Changes · Layer 2 › 16). Draw no hover on the frame.
- [ ] Section name: `Vertical Segment <type> - <Content> Section` (template) or `Section - <Content>` (library translation).

## 3 · Compare (`scripts/compare.js`)
- [ ] `spec` against each Must part's variant: **0 differences** (apart from width set by the row, or values the user approved).
- [ ] `spec` against the Format, depth 1: every difference listed as the user's call.
- [ ] `fit` on the section:
  - overflow and content box: 0;
  - side-by-side cards: matching layers at the same y, same line counts where it shows (tags, stats, titles);
  - text: no forced breaks on Mobile or Tablet, no double spaces, no one-word lines;
  - fractions on fixed sizes: 0;
  - hygiene: no styles from another file, no variables, no strokes in layout, no linked instances at all, no text without a style, no raw fills;
  - tablets only (`device: 'tablet'`, `theme` set): `fit › tablet` empty, each item names its Tablet rule; `spec` widths and wraps set by the Tablet rules sit in `tabletExpected`.
- [ ] `copy` against the content source: nothing missing; anything added has a yes; case changes follow the rules (sentence case, proper nouns).

## 4 · Look
- [ ] Screenshot the section next to its Format or Example (library translation: next to the original). List what you see that differs: colour, alignment, wrapping, spacing, icons, anything that looks off. Each item gets a layer link.

## 5 · Log
- [ ] Progress line: `✓ <Section> · <parts> · <layers> · compare <differences left>`.
- [ ] Anything left open goes into the report in its section's block, with the compare line or the screenshot that shows it.

## Checking a part on its own
Run part 3 for that part only: `spec` against its component variant (0 differences), then `fit`. Then part 4 with the component beside it.
