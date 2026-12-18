# Elucidata's Website Library Skills

Two skills in one plugin, `website-library`:
- **page-translation**: Elucidata's Website Library Correction and Translation Skill (below).
- **luminous-infographics**: website infographics in Polly Luminous colours. Skill by Akash Gupta; infographic system by Abhishek Sinha. See [Luminous infographics](#luminous-infographics-second-skill-from-170).

Installing or updating the plugin gives you both.

## Page translation

────────────────────────────────────────
Created by Akash Gupta · akash.gupta@elucidata.io · 96819 88824 · © 2026 Akash Gupta. See [NOTICE](NOTICE).

Corrects a Polly Dark web page against the **Website Design Library** in Figma and translates it into six final frames: Polly Dark Desktop, Tablet and Mobile, Polly Luminous Desktop, Tablet and Mobile. The rules live in the library, on the page **Page Translation — Process & Rules**. This skill runs that process with an AI agent, two AI reviewers and your approval at every step.

## Before you install
- **Claude Code** (app or terminal) or **OpenAI Codex**. A normal chat in claude.ai or ChatGPT can't run it.
- The **Figma connector** (Figma MCP server) added and signed in, with write access.
- **View access** to the Website Design Library, and **edit access** to the file you'll build in. Ask Akash Gupta for access.
- **Read access to this repository.**

## Install · Claude Code
Run these once, in a terminal:

```bash
claude plugin marketplace add albusakash/elucidata-teamskills
```

```bash
claude plugin install website-library@elucidata-teamskills
```

Then start a new session. Ask for it by name ("run page translation on the Partnership page"), or type `/website-library:page-translation`.

## Update · Claude Code
At the start of every run the skill compares its version with the one recorded in the library (Read Me › Usage log › Current skill version) and tells you when to update. To update:

```bash
claude plugin marketplace update elucidata-teamskills
```

```bash
claude plugin update website-library@elucidata-teamskills
```

Then restart Claude Code.

## Install · Codex
Codex uses the same skill format. Copy the folder `plugins/website-library/skills/page-translation` into Codex's skills folder, keeping the folder name. Check the Codex documentation for that folder's location on your machine. Add the Figma MCP server to Codex as well. To update, pull this repository and copy the folder again.

## How a run goes
1. The banner and the working agreement, ending with a light-hearted pledge (reply "I swear"), then the environment checks: tools, Figma sign-in, library access, edit access, skill version.
2. You make a page named after the website page (under ——— Final Pages ——— in the library) and paste the original frame at the far left. The AI shows an intake card (page name, frames, your name from Figma) for you to confirm.
3. A read-only first pass. Each section is matched to a library template, reformed into the closest library section, or (when nothing fits) given library translation; if more than 25% of sections have no template, the AI asks you first. The reply has an overview and outline, one Automatic table, Icons, Infographics, then one block per page section with only the items that need your call, and all open questions repeated at the end. Nothing is built until you say yes.
4. Six builds: Dark Desktop, Dark Mobile, Dark Tablet, Luminous Desktop, Luminous Mobile, Luminous Tablet. Each tablet (768) is made from its theme's approved Mobile frame, following Page Translation › Tablet. Each section is assembled from the library (the components, the Organisms formats and examples) and filled with your page's content, then checked by a compare script against the library, laid side by side with it, reviewed by The Librarian and The Tailor, checked again by the AI, and approved by you. Building in the library file is recommended; in another file you paste the library's section frames in by hand first.
5. Close-out: one notes card above each frame, the session's Usage log frame closed, a Translated pages row (after your yes), and any library requests for Akash Gupta.

Throughout the run the AI keeps one Usage log frame for your session in Read Me › Usage log and on your page, with a row each time it makes or changes something and every design decision you made.

The library itself is read-only: the AI only works on your page, its own Usage log frame, and the Translated pages row.

## Luminous infographics (second skill, from 1.7.0)
The same plugin also holds **luminous-infographics**, a separate skill that only makes website infographics in Polly Luminous colours. The skill is by Akash Gupta; the infographic system inside it (ten types, their rules, the spec format and the renderer) is built by **Abhishek Sinha** (abhishek.sinha@elucidata.io). It is not part of page translation and doesn't change it.

- **Use:** ask for an infographic ("make a flow infographic for this process", "which infographic type fits this?"), or type `/website-library:luminous-infographics`.
- **What it does:** decides whether a section should be an infographic, picks the type, writes a short spec, renders it at 1440 / 768 / 390 and fixes every warning. Only when you ask, it brings it into Figma with every colour linked to its Luminous style.
- **Needs:** Python 3 and a browser for the renderer (it loads its fonts and a YAML reader from the web); the Figma connector for the Figma step.
- **Codex:** copy `plugins/website-library/skills/luminous-infographics` into Codex's skills folder, as for page translation.

## Releasing a new version (owner)
1. Change the files and raise `version` in `plugins/website-library/.claude-plugin/plugin.json`, in `.claude-plugin/marketplace.json`, and in `SKILL.md` (the "Skill version" lines and the banner).
2. Run `claude plugin validate .` and push.
3. Change **Read Me › Usage log › Current skill version** in the library (node `976:9`) to the new version, so running copies ask to update.
4. If the report or reply format changed, replace the dated copy on Page Translation › Report format · confirmed and add a changelog row.

## Contents
```text
.claude-plugin/marketplace.json
plugins/website-library/
  .claude-plugin/plugin.json
  NOTICE
  skills/page-translation/
    SKILL.md
    reviewers/librarian.md
    reviewers/tailor.md
    scripts/compare.js
    templates/build-checklist.md
    templates/kickoff.md
    templates/self-check.md
    templates/report.md
    templates/session-log.md
NOTICE
README.md
```
