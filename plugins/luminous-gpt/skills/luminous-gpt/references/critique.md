# Critique

Change nothing. Look at the whole design first, full size and at phone size, and write down your first impression before measuring anything.

## Order
1. **Stop signs** (below).
2. **Foundation** (`foundation.md`): is it a good design at all?
3. **Luminous** (`rulebook.md`): is it ours? If it is clearly not an Elucidata design, skip this step, ignore the "mixed toolkits" stop sign, and judge background, depth and colour on whether they work.
4. **Content and science:** advice only.
5. **Score.**

## How to write a finding
Where it is, what is wrong, how to fix it, and one label:
- **Must fix:** people cannot read it, it is wrong, or it breaks the brand.
- **Should fix:** it works, but it looks weaker or takes longer to understand.
- **Suggestion:** an idea that could make it better. Safe to ignore.

> **Must fix · Slide 3, bottom paragraph.** The text sits on the strongest pink, so it is hard to read (3.1:1, needs 4.5:1). Fade the gradient to white under it.

Give the top five at most, worst first. Start with what works, in one honest line. If the design is good, say so and stop.

## Stop signs
Any one of these means it is not ready, whatever the score.
- **Unreadable:** text is too small or too faint on a phone.
- **Mixed toolkits:** data dots with a card, shape or colour gradient.
- **Wrong science:** a term, drawing or claim is incorrect.
- **Broken logo:** stretched, recoloured or covered.

## Scorecard
Score each line 0, 1 or 2.

| What to look at | 2 · Strong | 1 · Nearly | 0 · Not there |
|---|---|---|---|
| Message | One idea, understood in three seconds | Clear, but something competes with it | Several messages at once |
| Composition | The eye lands once, and placement feels meant | Good order, but slightly off balance | No clear place to look |
| Breathing room | About 40% empty, and it feels calm | A little tight in one area | Every space is filled |
| Background | Plain and clinical, no colour | Slightly too dark or too tinted | Colour or a gradient in the ground |
| Hero | One drawing, card or shape, with a clear reason | Right hero, wrong size | Two heroes, or an empty card |
| Depth or light | Dots: one focus point, near and far. Cards: one rich corner. Shapes: soft gradient inside | Focus or light is a bit uneven | Flat, or sharp in several places |
| Contrast | Strong light and dark, and every text passes | Passes, but looks a little pale | Bleached, or text fails |
| Type | Three clear sizes, right fonts, sentence case | One size or weight too many | Mixed fonts, or text squeezed in |
| Colour | Two or three colours, purple still leads | One colour without a job | Many colours, brand is lost |
| Fit | Works as a thumbnail and in its set | Works at full size only | Cropped, or does not match its set |

- **16 to 20 · Ready.** Share it.
- **12 to 15 · Close.** Fix every 0, then the easiest 1s.
- **Under 12 · Rework.** Go back to the message and the hero first.

A stop sign overrides the score. Say it that way: "12 out of 20, and not ready, because the dots share the frame with a card."

A deep, edge-to-edge slide counts as "2" for background and breathing room when the text has clear space around it. In a festival piece, purple only needs to lead in the logo.

Score honestly. If you made the design, score it as if someone else did.

## Measuring a design you did not make
For contrast in a PNG, pick a spot beside the text with the same background:
`python3 scripts/check.py --image design.png --box x,y,w,h --ink "#1B1726"`

## Converting
Give the top problems first. Rebuild on a copy. Keep every word unless you say otherwise. Anything you cut, moved or shortened goes in a list called **Text changes to approve**, with the original beside it.
