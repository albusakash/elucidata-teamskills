<!-- Part of Elucidata's Website Library Correction and Translation Skill · Created by Akash Gupta · © 2026 Akash Gupta. See NOTICE. -->

# Template · Builder self-check

Fill in after each build, before the reviewers start (Page Translation › AI review › 1b · Builder self-check). Every count comes from `scripts/compare.js` output or a read of the file, never from memory or an estimate. Fix every fail, re-run the compare on the sections you fixed, then fill in "After fixes". Show the table to the user and give it, with the compare output, to both reviewers.

---

**Builder self-check** · {{frame name}} ({{id}}) · content from {{source frame id}} · {{n}} sections, {{n}} layers

| # | Check | How it's measured | Before fixes | After fixes | Pass |
|---|---|---|---|---|---|
| 1 | Parts against their component | `spec` against each Must part's variant: differences left (not counting width set by the row, or values you approved) | {{n}} | {{n}} | ✓ / ✗ |
| 2 | Formats against Organisms | `spec` depth 1 against each section's Format: differences, each listed as your call | {{n}} | {{n}} | |
| 3 | Overflow and content box | `fit` › overflow: children past their parent's content box, rows wider than the box, layers outside an unclipped parent | {{n}} | {{n}} | |
| 4 | Side by side | `fit` › alignment: matching layers in a row at different y, different line counts, cards of different heights | {{n}} | {{n}} | |
| 5 | Text | `fit` › text: forced breaks (Mobile, Tablet), double spaces, spaces before a break, one word per line | {{n}} | {{n}} | |
| 6 | Copy | `copy`: missing / added without a yes / order changed | {{m}} / {{a}} / {{o}} | {{m}} / {{a}} / {{o}} | |
| 7 | Hygiene | `fit` › hygiene: styles from another file, variables, strokes in layout, linked instances (any), texts without a style, raw fills | {{n}} | {{n}} | |
| 8 | Fractions | `fit` › fractions on fixed sizes | {{n}} | {{n}} | |
| 9 | Icons | Rebuilt from the Icon variant, never linked: container as the component (size, radius, fill, stroke, blur), Glyph a plain frame of the component's size that clips; the drawing sized by the 10% rule against the locked drawing size (21.25 / 17 / 34), centred as on the locked pages, never stretched; line weight as the user chose (open until asked after the reviews; sample review only if confirmed); ink in the variant's glyph colour; product marks copied from Iconography (Changes · Layer 1 › 12, Migration › Caution); `fit` › icons | {{n}} off | {{n}} off | |
| 9b | Luminous hover colours (Luminous builds) | Changes · Layer 2 › 16: the notes list names each card group's bloom order, each Resource Card's Badge tone (never orange) and each Highlight top-line colour; cyan, pink and blue appear only in evidence keys with a legend, the Stat Block accent, card blooms and top lines | {{n}} | {{n}} | |
| 10 | Values off the primitive scale | Library translation sections and drawings only: spacing, gap, radius, stroke weight, shadows more than 4% or 1 px from a primitive and not confirmed (Ground rules › Primitive values · the 4% rule) | {{n}} | {{n}} | |
| 10b | Tablet rules (tablets only) | `fit` › tablet with `device: 'tablet'` and the theme: each item names its Page Translation › Tablet rule; `tablet991Info` reported, not counted | {{n}} | {{n}} | |
| 11 | Side-by-side look | Sections screenshotted beside their Format, Example or original; differences seen and not yet in rows 1–10 | {{n}} sections · {{n}} seen | {{n}} | |

**Fails left after fixes:** {{list with layer links and the compare line, or None}}
