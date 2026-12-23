# Cards and colour

A card points at one thing: a number, a title, a list or a message. The ground stays plain. One card per frame.

| Style | `make.py` | Use it for | Recipe at 1080 px |
|---|---|---|---|
| **Plain** | `plain` | Facts, tables, sources | White, corners 28, shadow 0 28 70 −10 Neutral/950 at 9% |
| **Gradient outline** | `outline` | Lists, steps, questions | 4 px line from the top left: Purple/600, Pink/400, Orange/300. No fill, no shadow. About 77% wide, set in from the left |
| **Corner light** | `corner` | Events, one idea | White. Pink/300 at 95% from the top right corner, Purple/300 at 90% from the top edge, both fading to 0 |
| **Full gradient** | `number` | One big number | One colour family, covered by a white fade: 0% at 42% height to 100% at 70%. Number 440 px, unit 96, body 42 |
| **Glass** | `glass` | A message over colour | See below |
| **Deep** | `deep` | Strong statements, openings, closings | Purple/800, Purple/500 light from the top right, Pink/500 glow from the bottom left. White text |
| **Deep, full frame** | `deep` + `"full": true` | First or last slide | Purple/900, Purple/600 light from the top left, Pink/600 from the top right. White logo |

Inside space 56 to 64 px. Shadows are neutral grey or absent. A purple shadow does not suit every card, so it is not used.

## Glass
Glass needs something worth blurring, and it must hold a message.
- **Over simple shapes** (`"over": "shapes"`): two overlapping circles, with the pane covering their lower half.
- **Over colour** (`"over": "colour"`): one colour family, with the pane at the bottom.
- Never over data dots. Never a pane inside a pane. Nothing sits on top of the pane except its text.

In Figma, use the **Glass** effect, not background blur: light 90%, angle −45°, refraction 90, depth 70, dispersion 20, frost 24, white fill at 50%, corners 44. The renderer copies this with an SVG filter, which works in Chrome and Edge. On a live web page in other browsers, fall back to plain background blur.

## Colour families
Each one is a base colour with three soft lights: top left, right edge, bottom right. One area is always deeper, so it never looks bleached.

| Family | For | Base | Top left | Right | Bottom right |
|---|---|---|---|---|---|
| `dawn` | The everyday default | Purple/100 | Purple/400 | Pink/300 | Orange/300 |
| `clear` | Data, technology | Blue/50 | Cyan/300 | Blue/300 | Purple/300 |
| `bloom` | People, culture | Pink/50 | Pink/400 | Purple/300 | Pink/200 |
| `fresh` | Growth, results | Green/50 | Cyan/300 | Green/300 | Mustard/200 |
| `warm` | Festivals, events | Orange/50 | Orange/300 | Pink/300 | Mustard/300 |

- **Everyday order:** dawn, clear, bloom, fresh, warm.
- **When it needs a pop:** fresh, clear, bloom, dawn, warm.
- Reading text never sits on the strongest colour.

All colour steps are in `assets/values.json`.
