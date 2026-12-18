# Types, limits and spec fields

The infographic system built by Abhishek Sinha (p-lumi), unchanged except that colours are named by Luminous style (`colours.md`).

## Pick the type by the question

| Question the graphic answers | Type | Limits |
|---|---|---|
| What happens, in order? | `flow` | 1–3 input groups (≤ 6 items each), 3–7 stages, 1 output; per stage an optional `note` (≤ 8 words) and `gate`; one `loop` |
| How did we get from many to the right few? | `funnel` | 3–5 steps; last step `kind: outcome`; body ≤ 40 words |
| What happens inside the core? | `hub` | 1 core, 4–8 capabilities, ≤ 8 inputs, ≤ 4 outputs, ≤ 5 trust badges |
| What is built on what? | `stack` | 2–5 layers (bottom first), ≤ 12 chips per layer, 1 side note |
| What is this connected to? | `network` | 1 centre, 5–12 nodes, ≤ 10 cross-links, ≤ 1 highlighted path |
| What changes, before and after? | `compare` | 1 before, 1 after; `shape` edge, pile, grid or list; ≤ 8 items, ≤ 6 edges, ≤ 3 points each |
| What happened in this project, step by step? | `run` | 1 starting point, 3–5 steps, ≤ 4 chips per step, 1 result (value + unit) |
| What repeats, and how often? | `cycle` | 3–6 stages around a cadence |
| Who does which part? | `swimlane` | 2–3 owners, 3–6 steps; a step can belong to all owners (`lane: all`) |
| What does one record hold? | `anatomy` | 1 object, 4–8 parts, examples ≤ 7 words |

Over a limit: split into two graphics or cut. Never squeeze.

Stages are `polly` unless they are an expert step. Network nodes default to `entity`. Kinds and their colours: `colours.md`.

## Writing the spec

Shared fields: `type`, `kicker` (optional mono label), `title` (the takeaway, sentence case, ≤ 90 characters), `summary` (optional), `metrics` (≤ 3; each needs `value` and `unit`; `source` is shown when given and never required: content arrives verified).

Labels are sentence case, plain words, ≤ 4 words, no snake_case. Quote any value that contains a comma inside `{…}`.

Icons are PDS icon names, by what the glyph draws: document, documentAdd, table, tableAdd, database, databaseAdd, databaseSettings, molecule, network, check, verified, search, users, cohorts, medicine, ai, insight, aiChart, warning, trend, flow, pipelines, pollyFlow, curation, reviewerTasks, list, key, explore, collections, image, video, audio, config, pending, gauge, mail, chat, idCard, attach, refresh, addCircle, flag. Products use `product:<name>`: `polly`, `polly-kg`, `polly-scout`, `polly-xtract`, `polly-pipelines`, `polly-flow`, `omix`, `cohorts`, `data-product`, `workspaces`, `application`, `co-scientist`. If nothing fits, omit the icon.

Every type has a worked example in `assets/specs/<type>.yaml`; start from it. Fields beyond the shared ones:

```yaml
# flow, per stage                          # compare
note: Every dataset scored per criterion   verb: structured into
gate: You confirm the query                before: {label, kind, caption, shape: edge|pile|grid|list,
group: Agents     # one panel per run               from, to, edges: [{label}], items, more, points}
loop: {from: 3, to: 3, label: Weak results re-scored}   # same stage = marker; to < from = arc back
                                           after:  {…same fields, plus icon and schema}
# run
input:  {tag, label, kind, icon, caption}  # cycle
steps:  [{tag, label, icon, chips: []}]    center: {caption: Every, label: 6 months}
result: {value, unit, source, caption}     stages: [{label, kind, icon, note}]

# swimlane                                 # anatomy
lanes: [{id, label, kind}]                 object: {from: Gene, relation: causes disease, to: Disease, caption}
steps: [{label, lane: <id>|all, icon, note}]   # or {label, icon, kind}
allLabel: Together                         parts: [{label, icon, example}]
```

## Breakpoints

Desktop (stage ≥ 1000 px) runs left to right at 1100 units wide. Below that, every type redraws the same parts top to bottom at the real stage width, so text keeps its size:
- flows, runs and swimlanes stack down one centred axis;
- a cycle keeps its ring on tablet and becomes a centred column with a return loop on phone;
- a hub keeps its radial core.

A list block (sources, data types) does not stack: on tablet its items sit in one row of equal columns, on phone in a 3-column grid with 10 px gaps. Never replace a graphic with a list, shrink it until the text is unreadable, or hide it.

Type: Inter 400, caps labels in JetBrains Mono 13, nothing under 13 px.
