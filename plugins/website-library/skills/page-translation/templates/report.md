<!-- Part of Elucidata's Website Library Correction and Translation Skill · Created by Akash Gupta · © 2026 Akash Gupta. See NOTICE. -->

# Template · Step report

Use after each build, once the self-check is done, both reviewers have reported and you have checked every finding in the file. Format: Page Translation › AI review › 12 · Report. Fill in every part, in order; write "None" for an empty part. A summary or an "area" table never replaces the change list. Every finding quotes its values and links to its layer in Figma. Always say which page and frames the review ran on.

---

`{{Page}} · Step {{n}}/4 {{frame type}} · frame {{id}} · library {{version}} · skill {{version}}`

**1 · Header**
{{Page}} · Step {{n}}: {{before frame}} → {{after frame}} · compared with {{Tech Page final frame}} · library {{version}} · {{date}}

**2 · Summary**
{{layers checked}} layers checked, {{matched}} matched · findings: {{n}} Automated · confirm once, {{n}} Needs your confirmation, {{n}} Outside the library · self-check: {{n}} of 10 rows pass

**3 · Builder self-check**
The `templates/self-check.md` table, with both columns filled in.

**4 · Change list** (per frame; one row per finding)

| # | Section | Layer (link) | What's wrong (quoted value) | Should be (locked layer named, quoted value) | Kind |
|---|---|---|---|---|---|
| 1 | | | | | |

**5 · Changes from the approved plan** (each one needs your yes)
- P1 {{approved item number}}: approved "{{what was approved}}" → now {{what was done or is recommended}}, because {{reason}}.

**6 · Bindings changed**
Styles attached: {{n}} · styles from another file swapped: {{n}} · typography variables replaced by text styles: {{n}} · other variables removed: {{n}} (should be 0) · variables added: {{n}}

**7 · Needs your call**
- N1 {{item}}. *Recommended:* {{answer}}.

**8 · Wrong findings and why**
- {{reviewer · finding · what is actually true · why it was wrong}}

**9 · Missed by reviewers**
- {{what you found yourself}}

**10 · General flags · not from the translation**
- {{where in the original · why · suggestion}}

**11 · Your steps** (things only you can do in Figma; always this table)

| Page | Location | Layer (link) | Currently | Change to |
|---|---|---|---|---|

**12 · Not checked**
- {{and why}}

**Library requests for Akash Gupta**
- {{what is missing · where it came up · what was used meanwhile}}

**Reply with:** "approve all", or "approve all except {{numbers}}". Nothing is applied without your yes. After the fixes I re-run the self-check rows they touch and show before and after counts.
