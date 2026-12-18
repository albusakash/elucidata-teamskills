# Colours: Luminous paint styles only

The renderer's colours are the same values as our Polly Luminous paint styles in the Website Design Library (`Luminous/<Hue>/<step>`). Checked on 2026-12-18 against the library's live styles: all ten example infographics render with 36 solid colours, and every one of them is a Luminous style. Name colours by their style, never by hex, and in Figma link every fill and stroke to its style (`scripts/link-luminous-styles.js`).

## Kinds (colour is set by kind, never chosen)

| kind | means | fill | stroke | ink (icons, tags) | solid (bands, dots) |
|---|---|---|---|---|---|
| `public` | open sources: GEO, PubMed, TCGA | Cyan/50 | Cyan/300 | Cyan/700 | Cyan/500 |
| `proprietary` | the client's data: internal, CRO, assay, EHR | Pink/50 | Pink/300 | Pink/700 | Pink/500 |
| `polly` | our platform, processing, the core | Purple/50 | Purple/300 | Purple/700 | Purple/600 |
| `outcome` | what the client gets | Orange/50 | Orange/300 | Orange/700 | Orange/400 |
| `method` | technical detail, how | Blue/50 | Blue/300 | Blue/700 | Blue/700 |
| `expert` | people reviewing or deciding | Green/50 | Green/300 | Green/700 | Green/400 |
| `entity` | genes, diseases, drugs, tissues | White | Neutral/300 | Neutral/700 | Neutral/500 |

All names are under `Luminous/`. Text is always ink: Neutral/950.

## Everything else

| Part | Style |
|---|---|
| Text, labels | Neutral/950 |
| Notes, captions, secondary text | Neutral/700 |
| Muted labels, step numbers | Neutral/600, Neutral/500 |
| Connectors and arrowheads | Neutral/400 |
| Highlighted connector, loop, verb tag | Purple/600 (line), Purple/700 (tag text) |
| Inner links (hub, anatomy) | Purple/400, Purple/300 |
| Hairlines, dividers, empty bars | Neutral/200, Neutral/300 |
| Tile halo, track rings | Neutral/50, Purple/100 |
| Core disc (hub, network, anatomy) | radial Purple/400 → Purple/600 → Purple/800 |
| "Source needed" text (preview only) | Mustard/900 |
| Page background behind a graphic | Neutral/50 |

## Not a Luminous style (as of 2026-12-18)

These parts of the renderer use values the library has no style for. Do not create a style or colour for them (house rule): leave them as they render and list them in the report until the library owner decides.

| Part | Value in the renderer | Where |
|---|---|---|
| Card and tile shadow | #3C286E at 10%, y 6, blur 8 | every type |
| Glow behind the core or output | the kind's solid at 18–40%, blur 22 | hub, network, anatomy, cycle, flow, run, funnel, stack output |
| Band gradient | the kind's solid at 92% → 62%, top to bottom | funnel, stack |
| White edge on bands and the core | White at 75–82% | funnel, stack, hub, network |
