# The renderer

`make.py` turns a short brief into finished PNGs, without Figma. It needs Python 3.8+ and Chrome, Edge or Chromium. Fonts, drawings and logos are included.

```bash
python3 scripts/make.py brief.json --out my-post            # PNGs at the real size
python3 scripts/make.py brief.json --out my-post --scale 2  # twice the size, for print
python3 scripts/make.py brief.json --out my-post --pdf      # also all-slides.pdf, which LinkedIn carousels need
python3 scripts/check.py my-post                            # measure it
```

Write the brief to the person's folder, not into this skill. Every slide takes about two seconds.

## Brief
```json
{"format": "portrait",
 "slides": [
  {"style": "dots", "drawing": "cell", "headline": "How to judge a drug target"},
  {"style": "outline", "headline": "Start with three questions",
   "items": [["Is it linked to the disease?", "Look for more than one study."], ["Can a drug reach it?", "Check what has been tried before."]]},
  {"style": "glass", "headline": "A link is not a cause", "support": "“Causes” is a bigger claim, and it needs stronger proof."},
  {"style": "number", "kicker": "What good evidence saves", "number": "6", "unit": "months", "support": "to assess 10 AML differentiation targets."},
  {"style": "deep", "full": true, "kicker": "Weighing a target right now?", "headline": "Bring us the decision in front of you", "support": "elucidata.io"}]}
```

For several separate posts in one file, add `"set": false` at the top. That turns off page numbers and carousel checks.

**Formats:** `portrait`, `square`, `story`, `header`, `deck`, `a4`.

## Styles
| `style` | Fields |
|---|---|
| `dots` | `drawing`, `shade` (`deeper`, `warmer`, `cooler`), `text` (`top` or `bottom`) |
| `shape` | `shape`: `target`, `link`, `evidence`, `candidate` |
| `plain` | `rows`: list of [label, text], up to five |
| `outline` | `items`: list of [title, note], up to five. Three is best |
| `corner` | `detail`: a small last line, such as time and place |
| `deep` | `full`: true fills the frame. `kicker`, `detail` |
| `number` | `kicker`, `number`, `unit`, `support`, `family` |
| `glass` | `over`: `shapes` or `colour`, `family` |
| `frost`, `focus` | `drawing`. `focus` also takes `window`: [x, y, radius] |
| `doc-cover` | `drawing` (a4 only) |
| `doc-page` | `body`: text, or ["h", "Subheading"], or ["key", "Key point"]. `page`: number (a4 only) |

**On every slide:** `label` (small capitals), `headline`, `support`, `name` (file name), `product`: ["polly-kg", "Polly KG"] on dots and shape slides.
**To adjust:** `\n` inside a text for an exact line break. `textWidth` in px for a narrower text block. `at`: {"x", "y", "scale"} to move a drawing. A longer headline already pushes the drawing down by itself, unless you set `at`.
A `drawing` can also be the path to your own SVG from `draw.py`.

`plain`, `outline`, `number` and `glass` are made for `portrait`, `square` and `story`. For `header` and `deck`, use `dots`, `shape` or `deep`.

## What `check.py` measures
Text size, fonts, margins, text that does not fit, overlaps, contrast at the worst spot, text on top of a drawing, word counts, number of sizes, empty space, and whether a carousel has a deep slide. "Empty" counts pale, plain areas, white cards included, so a deep slide shows 0%. It cannot see taste, science or a badly cropped drawing. That is your job.

## If it fails
- **No browser found:** install Chrome, or set `CHROME` to the browser's path.
- **A layout the renderer does not have:** build it in Figma, or write your own HTML with the values in `assets/values.json`. Keep every rule in `rulebook.md`.
