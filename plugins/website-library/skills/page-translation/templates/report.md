<!-- Part of Elucidata's Website Library Correction and Translation Skill · Created by Akash Gupta · © 2026 Akash Gupta. See NOTICE. -->

# Template · Step report

Use after each build, once the self-check is done, both reviewers have reported and you have checked every finding in the file. Fill in every part, in order; write "None" for an empty part. The format is the confirmed one (Page Translation › Report format · confirmed `1070:118`; AI review › 12). A summary or an "area" table never replaces it. Every finding quotes its values and links to its layer in Figma. Always say which page and frames the review ran on.

**Numbering rule:** the status line, Overview, Outline and closing parts are not numbered. Blocks take letters: A Automatic, B Icons, C Infographics, then the page's sections from D in page order, then General flags. Issues take numbers inside their block (A1, B2, D3 …). Sort every reviewer finding into its block and category.

---

`{{Page}} · Step {{n}}/6 {{frame type}} · frame {{id}} · library {{version}} · skill {{version}}`

### Overview
- **Step:** {{Page}} · Step {{n}}: content from {{content source frame}} → {{after frame}} · parts and formats: {{theme · device}} · library {{version}} · {{date}}
- **Mode:** {{Template translation / Library translation for sections: …}}
- **Compare:** parts {{n}} differences left · formats {{n}} · fit {{n}} · copy {{missing}} / {{added}} · side by side {{n}} seen
- **Checked:** {{layers checked}} layers in {{n}} sections · reviewers: Librarian {{coverage line}} · Tailor {{coverage line}}
- **Totals:** {{n}} automatic · {{n}} need your call · by category: Parts {{n}} · Naming {{n}} · Typography {{n}} · Colour {{n}} · Spacing & shape {{n}} · Render {{n}}
- **Builder self-check:** {{n}} of 11 rows pass

### Outline

| Block | Section (by content) | Built from | Compare left | Parts | Naming | Type | Colour | Spacing & shape | Render |
|---|---|---|---|---|---|---|---|---|---|
| D | {{Hero}} | {{Format · Must parts · Example}} | {{n}} | {{n or –}} | | | | | |

### A · Automatic · one yes for the whole table

| # | Section | Layer (link) | Category | Now → Becomes | Rule |
|---|---|---|---|---|---|
| A1 | {{section}} | {{layer}} | {{category}} | {{quoted value}} → {{quoted value}} | {{locked layer named, or Page Translation rule}} |

### B · Icons
Icon sizes follow the 10% rule against the locked drawing size; line weight after scaling and product names with another icon are asked. Line weight: suggest a sample review (line scaled with the drawing vs set to the slot's weight, beside a locked icon); make the sample frame only if the user confirms.
- B1 {{section}} · {{layer (link)}} · {{what's wrong, quoted}} → {{should be, locked layer named}}. *Recommended:* {{answer}}.

### C · Infographics
- C1 {{section}} · {{infographic}} · {{what's wrong, quoted}} → {{should be}}. *Recommended:* {{answer}}.

### D · {{Section name, by content}}
Only the items that need your call, grouped in this order; leave out empty categories. A section with nothing to decide is one line: `E · {{Section}} · nothing to decide`.

**Parts** · **Naming** · **Typography** · **Colour** (Luminous builds: the hover colours too, Changes · Layer 2 › 16) · **Spacing & shape** (padding, gap, width, Fill/Hug, alignment, radius, stroke weight, shadows) · **Render** (from your original / from the build)
- D1 {{layer (link)}} · {{what's wrong, quoted}} → {{should be: locked layer named and quoted, or nearest primitive and difference %}}. *Recommended:* {{answer}}.

### E, F … · one block per remaining section, in page order

### Closing parts

**Builder self-check**
The `templates/self-check.md` table, with both columns filled in.

**Bindings changed**
Styles attached: {{n}} · styles from another file swapped: {{n}} · variables from the original file removed: {{n}} · left: {{n}} (should be 0) · variables added: {{n}}

**Changes from the approved plan** (each one needs your yes)
- {{item number}}: approved "{{what was approved}}" → now {{what was done or is recommended}}, because {{reason}}.

**Wrong findings and why**
- {{reviewer · finding · what is actually true · why it was wrong}}

**Missed by reviewers**
- {{item number · what you found yourself}}

**Your steps** (things only you can do in Figma; always this table)

| Page | Location | Layer (link) | Currently | Change to |
|---|---|---|---|---|

**Not checked**
- {{and why}}

**Library requests for Akash Gupta**
- {{what is missing · where it came up · what was used meanwhile}}

### {{Next letter}} · General flags · not from the translation
Copy in your original; never mixed into the sections.
- {{letter}}1 {{section}} · {{where in the original}} · {{why}} · {{suggestion}}

### Questions waiting for you
Every question above, restated in full so it is clear on its own.

**Blocking** (I can't go on until you answer)
- {{item number}} · {{the full question}} *Recommended:* {{answer}}.

**Open** (can wait)
- {{item number}} · {{the full question}} *Recommended:* {{answer}}.

**Reply with:** "approve all", or "approve all except {{numbers}}". Nothing is applied without your yes. After the fixes I re-run the self-check rows they touch, show before and after counts, and add the commit to your Usage log frame.
