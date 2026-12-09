<!-- Part of Elucidata's Website Library Correction and Translation Skill · Created by Akash Gupta · © 2026 Akash Gupta. See NOTICE. -->

# Template · Session Usage log

One frame per session, in two places: **Read Me › Usage log** in the library (frame `976:2`, https://www.figma.com/design/GjQ0GACt0AmHOhoReHivcN/Website-Design-Library?node-id=976-2; session frames go in `Sessions`, `1071:2`) and **the working page**, above the original frame. How and when to fill it in: SKILL.md › Usage log. Each session writes only to its own frame. Rows are only ever added, never edited.

## 1 · The session frame

In the library, clone the hidden `Session / Template` (`1071:3`) to the end of `Sessions`, make it visible and fill it in. In another file, build the same frame on the working page: a vertical auto layout frame with these parts, in this order, as raw doc text (no styles, no new colours).

**Name:** `Session · {{YYYY-MM-DD}} · {{user name}} · {{page}}`

**Title:** `Session · {{YYYY-MM-DD}} · {{user name}} · {{page}}`

**For Akash:** `⚑ For Akash · {{None / No template · <page> · <n> of <m> sections unmatched / the library requests}}`

**Details** (one row):

| User | Tool and model | Skill version | Library version | File and link | Page and original frame | Mode | Status |
|---|---|---|---|---|---|---|---|
| {{name (email), from the Figma account}} | {{tool · model}} | 1.5.1 | {{latest changelog version}} | {{file name · link}} | {{page · original frame id}} | {{Template / Library (section by section)}} | {{Open / Closed}} |

**Commits** (a row at every commit; clone the hidden `Row / Template`):

| Time | Commit | Summary | Design decisions | Where |
|---|---|---|---|---|
| {{HH:MM}} | {{Working copy made / Built Dark Desktop / Fixes applied (Dark Desktop) / Notes cards / Close-out / Stopped}} | {{one line with counts, e.g. 9 sections · 38 automatic fixes · 6 decisions applied}} | {{each decision the user made, with item number and choice, e.g. D2 Outcomes: Highlight Icon Card · E3 card padding kept 28, not 24; or None}} | {{frame link}} |

**Library requests:** `{{None / list}}`

## 2 · What counts as a commit

Each time the AI makes or changes something on the file: the working copy, each completed build, each applied set of approved fixes, the notes cards, close-out. A "stop" or a failed write gets a `Stopped` row with what had changed. Automatic fixes appear as a count, never one by one; every design decision the user made is written out.

## 3 · Read Me › Translated pages (library `815:226`)

At close-out, after the user's yes, clone the last row of table `815:231` and fill in:

| Page | Frames | Built on | Last reviewed on | Status |
|---|---|---|---|---|
| {{page (page node id)}} | {{Dark Desktop id · Dark Tablet id · Dark Mobile id · Luminous Desktop id · Luminous Tablet id · Luminous Mobile id}}{{, in file … when not the library}} | {{library version}} | {{date}}: {{reviews run}} | {{Final / Open items: notes card id}} |
