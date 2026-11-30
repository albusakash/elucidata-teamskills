<!-- Part of Elucidata's Website Library Correction and Translation Skill · Created by Akash Gupta · © 2026 Akash Gupta. See NOTICE. -->

# Template · Builder self-check

Fill in after each build, before the reviewers start (Page Translation › AI review › 1b · Builder self-check). Use real counts read from the file, never estimates. Fix every fail, then fill in "After fixes". Show the table to the user and give it to both reviewers.

---

**Builder self-check** · {{frame name}} ({{id}}) · compared with {{source frame id}} and {{Tech Page final frame id}}

| # | Check | How it's measured | Before fixes | After fixes | Pass |
|---|---|---|---|---|---|
| 1 | Glyph size and offset | Each glyph against the source icon box (Migration › Caution) | {{n}} off | {{n}} off | ✓ / ✗ |
| 2 | Overflow | Children wider than their parent; text past its box | {{n}} | {{n}} | |
| 3 | Styles from another file | Fills, strokes, effects, and each text range | {{n}} | {{n}} | |
| 4 | Texts without a style | Count, by section | {{n}} | {{n}} | |
| 5 | Sizing against the locked frame | Fill/Hug/Fixed, grow, alignment, matched by layer name | {{n}} differ | {{n}} differ | |
| 6 | Strokes in layout | Auto layout frames with strokes counted in size | {{n}} | {{n}} | |
| 7 | Section fill on the section layer | Each section (Migration › Caution) | {{n}} wrong | {{n}} wrong | |
| 8 | Variables | Kept / removed / added, by property. Typography removed by text styles is expected; anything else removed is a fail | {{k}} / {{r}} / {{a}} | {{k}} / {{r}} / {{a}} | |
| 9 | Linked instances | Anything still linked except icon drawings | {{n}} | {{n}} | |
| 10 | Card heights per row | Rows where side-by-side cards differ in height | {{n}} | {{n}} | |

**Fails left after fixes:** {{list with layer links, or None}}
