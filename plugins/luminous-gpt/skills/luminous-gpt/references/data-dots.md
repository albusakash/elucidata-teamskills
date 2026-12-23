# Data dots

Our own illustration style: biology drawn as data. It always stands alone on the clinical ground. No card, glass, shape or colour gradient near it.

## Ready drawings (`assets/drawings/`, 1080 × 1350 SVG)

| Name | What it is | Best for |
|---|---|---|
| `cell` | A cell cut open in 3D, core in focus, other cells barely visible | Carousel covers. It leaves on the right |
| `graph-left` | Knowledge graph coming in from the left | Slide 2, after a cover that leaves on the right. The favourite of the two |
| `graph-centred` | Knowledge graph, calm and complete | Single posts, blog headers, decks |
| `dna` | Right-hand double helix, off the right edge | Genomics, targets, DNA Day |
| `christmas` | A tree made of dots | Christmas |
| `new-year` | A cell dividing, with dull grey cells around it | New Year, growth |
| `holi` | Five streams of colour thrown up | Holi |
| `republic-day` | Three ribbons that touch | Republic Day, Independence Day |

They are vectors, grouped by how far each part sits from the focus. `make.py` places them correctly in every format. In your own layout, never let a drawing end in a hard straight line inside the frame: push that edge outside, or fade it.

## Shades
Reach for them in this order, one set per piece:
1. **`deeper`** (default): purple, pink, cyan
2. **`warmer`**: purple, pink, orange. Events and warmer campaigns
3. **`cooler`**: purple, blue, cyan. Data and technology

Christmas, Holi and Republic Day keep their own colours.

## Two alternates
Only on the clinical ground, and rarely:
- **Frost fade** (`"style": "frost"`): sharp dots melt into soft ones. For a background behind text.
- **Focus window** (`"style": "focus"`): everything is soft except one clear circle. For "finding the answer" stories.

## Drawing something new
Use `scripts/draw.py` with a small scene file. Start from one in `assets/scenes/`: `graph`, `rare-disease` (one bright node in a grey graph), `glowing-cells` (warm cells, for Diwali), `ribbons` (three flowing strands, for data pipelines).

```bash
python3 scripts/draw.py my-scene.json --out my-drawing.svg
```

```json
{"camera": {"distance": 3.3, "zoom": 1150, "x": 540, "y": 865, "tilt": [-10, 12, 0], "focus": [0, 0, 0], "sharp": 0.46, "blur": 0.03},
 "spheres": [{"at": [0, 0, 0], "r": 0.36, "colour": "purple"}, {"at": [0.8, 0.5, -0.4], "r": 0.18, "colour": "cyan"}],
 "links": [[0, 1]]}
```

- `at` is left/right, down/up, far/near. The picture spans about −1.5 to 1.5.
- `focus` is the point that is sharp. `sharp` is how far around it stays sharp. `blur` is how fast it softens.
- `x`, `y` move the whole picture. Keep the headline area clear: with a headline at the top, `y` is about 865 to 900.
- **`spheres` and `links`** for graphs and diagrams: perfect circles, one finish.
- **`shells`** for living things: `{"at", "r", "colour", "dots", "open": 58, "wobble": 1, "stretch": [1,1,1]}`. `open` cuts a window in degrees so you see inside. Put a small closed shell (`"open": 0`) inside as the nucleus.
- **`neighbours`** for dull cells far behind: `{"x": 120, "y": 800, "r": 135, "blur": 5, "strength": 0.3}` in canvas pixels.
- **`ribbons`** (`{"y": 0.36, "colour": "orange"}`) and **`streams`** (`{"angle": 90, "colour": "cyan"}`) for flowing and thrown colour.
- `density` for everything: 1 is normal, 0.6 is airy.
- Colours: purple, pink, cyan, blue, green, orange, red, mustard, grey, white.

## Before you accept a drawing
1. Is it one clear subject from biology, data or our work?
2. Is only one place sharp?
3. Does the ground show through?
4. Does it look 3D, with light at the top left and dark at the bottom right?
5. Does anything touch the headline, or end in a hard cut?
6. Is the biology right? If you are not sure, say so.
