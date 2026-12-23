# Building in Figma

Use this when Figma is connected and the person wants something editable. Load the connector's own `figma-use` guidance before the first write.

## Before you write
- Work in the file the person names. Never in the Website Design Library, and never on their original frame: work on a copy beside it.
- Say what you will make and where.

## Setting up
- One frame per slide, at the real size, named `<Piece> / 1 Cover` and so on. Clip content.
- Text: Space Grotesk Regular, Inter Regular, JetBrains Mono Regular. Sizes from `formats.md`, spacing from `values.json`.
- Use auto layout for text groups and cards. Set **strokes included in layout** to off on every auto layout frame.
- If the file has Luminous colour styles, use them. If not, use the exact values. Do not add styles to someone's file without asking.

## Drawings
Import the SVG from `assets/drawings/`. It comes in as grouped, editable shapes. Blur may not survive the import, so set it yourself. The number at the end of each group's name is its **layer blur in Figma**: `links-figma5` gets a layer blur of 5, and `sphere-05-figma0` stays sharp.

If that is too slow, place a PNG from `make.py` instead and say that the drawing is a picture.

**Never shrink a layered drawing again and again.** Figma can draw the blurred layers in the wrong place on screen. For a small copy, export the big one and place it as a picture.

## Effects
- **Clinical ground:** linear gradient #F8F8F8, #FFFFFF at 62%, #F7F6F9, on a slight angle, plus a white radial glow (85% to 0%) from the top left.
- **Glass:** the Glass effect, not background blur. Values in `cards.md`.
- **Neutral shadow:** Neutral/950 at 9%, y 28, blur 70, spread −10. Turn off "show behind transparent areas", or the glass turns grey.
- **Outline:** 4 px inside stroke with a linear gradient from the top left.

## Before you finish
Take a screenshot of every frame and look at it. Check the text sizes, margins and contrast from `foundation.md` by measuring, then score it with `critique.md`.
