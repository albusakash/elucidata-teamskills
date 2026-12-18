<!-- Part of Elucidata's Website Library Correction and Translation Skill · Created by Akash Gupta · © 2026 Akash Gupta. See NOTICE. -->

# Template · First-pass reply

Use after the first pass (Page Translation › First pass `972:72`), once the intake card is confirmed and, for a page with no template, the user has confirmed the mode. One message, every part, in this order. The format is the confirmed one (Page Translation › Report format · confirmed `1070:118`).

**Numbering rule:** the status line, Overview, Outline and closing parts are not numbered. Blocks take letters: A Automatic, B Icons, C Infographics, then the page's sections from D in page order, then General flags. Issues take numbers inside their block (A1, B2, D3 …), so the user can approve by number. Write "None" for an empty block. Every item that needs the user's call has a recommended answer. Nothing is built until the user replies. This template is never replaced by a summary.

---

`{{Page}} · Step 0/6 First pass · frame {{original id}} · library {{version}} · skill {{version}}`

### Overview
- **Mode:** {{Template translation / Library translation, section by section: {{n}} of {{m}} sections have no template}}
- **References used:** {{library version}} · {{library variables: yes / none, so binding is skipped}} · components (Must) · Organisms doc {{version}} (Format, Card grids) · examples from Tech Page Final · v0.40 · changelog rows after v0.40 that touch this page: {{list, or None}}
- **Working file:** {{the library, page under Final Pages / <file>: frames you'll paste by hand, listed in Questions}}
- **Your page now:** **{{frame name}}** · {{width × height}} · {{n}} sections · from its old file: {{styles (count), variables (layers), components}}
- **Totals:** {{n}} automatic · {{n}} need your call · by category: Parts {{n}} · Naming {{n}} · Typography {{n}} · Colour {{n}} · Spacing & shape {{n}} · Render {{n}}
- **Footer and Sub Footer:** replaced with the library versions (not a question).

### Outline

| Block | Section (by content) | Match | Built from (Format · Must parts · Example · grid) | Parts | Naming | Type | Colour | Spacing & shape | Render |
|---|---|---|---|---|---|---|---|---|---|
| D | {{Hero}} | {{exact / reform into <library section> / library translation}} | {{Organisms Hero copy id · Stat Frame 237:53, Button 605:14 · Tech Page Hero · –}} | {{n or –}} | | | | | |

The "Built from" column is the build plan: each part is cloned from the variant named, in all six versions (tablets use the Mobile variants, laid out by Page Translation › Tablet).

### A · Automatic · one yes for the whole table

| # | Section | Layer (link) | Category | Now → Becomes | Rule |
|---|---|---|---|---|---|
| A1 | {{section}} | {{layer}} | {{category}} | {{quoted value}} → {{quoted value}} | {{Page Translation rule, or locked layer named}} |

(Covers, where they apply: strokes out of layout, Section Header format, buttons and their mapping, styles from another file swapped, variables from the original file removed, text styles by slot, card symmetry, rounding, values within 4% or 1 px of a primitive, heading levels checked, icons and infographics.)

### B · Icons
Icon sizes follow the 10% rule against the locked drawing size; line weight after scaling and product names with another icon are asked.
- B1 {{section}} · {{icon item}} · {{what and why}}. *Recommended:* {{answer}}.

### C · Infographics
What I checked: {{changelog rows, Infographics page, Read Me › Parked, Page Translation, Migration}}. Result: {{what the library covers today}}.
- C1 {{section}} · {{infographic}}: {{library part, or kept as drawn (names tidied, styles swapped)}}. *Recommended:* {{answer}}.

### D · {{Section name, by content}} · {{match}}
Only the items that need your call, grouped in this order; leave out empty categories. A section with nothing to decide is one line: `E · {{Section}} · nothing to decide`.

**Parts**
- D1 {{layer (link)}} · {{what it is now}} → {{library part}} · {{what differs}}. *Recommended:* {{answer}}.

**Naming**
- D2 section · "{{current name}}" → "{{Vertical Segment <type> - <Content> Section / Section - <Content>}}" · {{name against tag or heading}}. *Recommended:* {{answer}}.

**Typography** · **Colour** (Luminous builds: the hover colours too, Changes · Layer 2 › 16) · **Spacing & shape** (padding, gap, width, Fill/Hug, alignment, radius, stroke weight, shadows)
- D3 {{layer (link)}} · {{quoted value}} → {{nearest primitive or library value}} ({{difference %}}) · design decision. *Recommended:* {{answer}}.

**Render** (clipped or overflowing text, overlaps, missing images, icons that don't show)
- D4 {{layer (link)}} · {{what}} · {{from your original / from the build}}. *Recommended:* {{answer}}.

### E, F … · one block per remaining section, in page order

### {{Next letter}} · General flags · not from the translation
Copy in your original; never mixed into the sections.
- {{letter}}1 {{section}} · {{where in the original}} · {{what}} · {{suggestion}}

**Rulebook defaults changed:** {{anything recommended above that differs from a Page Translation rule, with the rule named, or None}}

### What happens next
Your page becomes six frames on **{{working page}}**, to the right of the original (Desktop, Tablet, Mobile per theme), each with one notes card centred above it. They are built in this order:
1. **{{Page}} · Polly Dark · Desktop**: this step, about {{time}} including the self-check and both reviews.
2. **{{Page}} · Polly Dark · Mobile**, from 1.
3. **{{Page}} · Polly Dark · Tablet**, from 2 once you approve it.{{ I'll ask you then: hero / parts Mobile leaves out, if any}}
4. **{{Page}} · Polly Luminous · Desktop**, from 1. I'll ask you then: {{always-ask items on this page}}.
5. **{{Page}} · Polly Luminous · Mobile**, from 4.
6. **{{Page}} · Polly Luminous · Tablet**, from 5 once you approve it.

Your session's Usage log frame gets a row each time I make or change something.

### Questions waiting for you
Every question above, restated in full so it is clear on its own.

**Blocking** (I can't build until you answer)
- {{item number}} · {{the full question}} *Recommended:* {{answer}}.

**Open** (can wait)
- {{item number}} · {{the full question}} *Recommended:* {{answer}}.

**Reply with:** "approve all" (A and every recommendation), or "approve all except {{numbers}}" with your answers.
