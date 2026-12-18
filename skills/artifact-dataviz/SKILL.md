---
name: artifact-dataviz
description: Use when building or reworking a single-page HTML artifact that explains, presents or reports something to a person - explainers of processes, automations and AI agents, reports with numbers, analyses and proposals for clients, before/after comparisons, workflows, project status pages, concept presentations shown in a call. Load it together with artifact-design when that skill is available. Triggers include "make an artifact", "explain this visually", "more dataviz", "a page for the client", "presentation", "diagram", "flowchart", "visual report", "in our brand", and any page that will be shown in a meeting or sent to someone who did not follow the work. Not for documents meant to be edited as text, slide files (.pptx), or production websites and landing pages.
license: MIT
compatibility: Designed for Claude Code and claude.ai artifacts; works for any self-contained HTML page. The check scripts need Python 3, and Node 22+ with Chrome or Chromium.
metadata:
  author: Alessandro Pezzano
  version: "1.0.0"
---

# Artifact dataviz

A good artifact **shows and tells at the same time**: every important concept gets a visual form (a diagram, a chart, a real example, an interaction) and, next to it, a complete written explanation that stands on its own for someone who never saw the conversation that produced it. Readers reject both failure modes: a page of text reads as a wall to skim, a page of graphics without explanation reads as decoration they cannot interpret. Cutting text is never the goal. The only text you cut is text that repeats what the figure already shows plainly, or what this particular reader already knows.

## Load first

- `artifact-design`, if your environment has it (Claude Code with artifacts, claude.ai): it is the page contract (skeleton, CSP, themes, phone width, title). This skill sits on top of it. Without it, read `references/page-contract.md`.
- `dataviz`, if available, whenever the page contains a data chart (form, validated colors, hover).
- `artifact-diagramming`, if available, whenever the page contains diagrams or flows.
- Optional: the Refero MCP or the `refero-design` skill to find a visual direction when there is no brand; a final read of `references/sources.md` section 1 (anti-slop checklist). Do not run full website pipelines (taste-skill, Impeccable) for a single page; their principles are already distilled here.

## When rules conflict

1. The user's own words in the request.
2. The brand of the recipient, or the author's own brand when the page presents the author's work (`references/brand-and-direction.md`).
3. The rules of this skill.
4. The general bans on AI-looking design (eyebrows, hero metrics, monospace as a costume, hairlines everywhere). Where a brand prescribes one of these (monospace for data, ruled tables), the brand wins.
5. The defaults of `artifact-design`.

## Procedure

1. **Reader card.** Write it as an HTML comment at the top of the file, five lines: who reads (name and role); what they already know; what they do not know (everything that was born during the work: labels, options, codes, tests, numbered decisions); what they must understand or decide after reading; tone and language (formal or informal address, commitment or illustration only, which language).
2. **Fact inventory.** List the claims the page will make, each with its source (notes, data, files, conversation). A claim you inferred does not go in as a fact: if it can be checked, check it; if not, ask the user before publishing. For every number: period, total, unit, and who measured or estimated it.
3. **Outline as an argument.** One line per section: *claim title → what you see → what you explain → detail on demand*. Choose the visual form from the concept (`references/visual-forms.md`). At least one section shows **the real thing**: the email and the draft it produces, the quote, the screen, the notification, the message.
4. **Text before markup**, following `references/writing.md`. Then run the filters in “What never goes in”.
5. **Visual direction and tokens**: the brand, or a direction taken from the subject, written into the `:root` block.
6. **Build** following the section contract and the budget below. Motion and interaction only where they do a job, with the recipes in `references/motion-and-interaction.md` (recipe 5.1 is the base of the others). If the page will be shown in a call, add the “Present” mode from `references/presentations.md`: the page still reads by scrolling and becomes a presentation with one button.
7. **Check, one round.** Paths are relative to this skill's directory:
   ```bash
   node scripts/screenshot.mjs page.html <out-dir> --reduced
   python3 -I scripts/check.py page.html --text <out-dir>/text.txt
   ```
   Look at the first screen and two or three slices of the page (desktop light, phone dark), fix everything in one pass, then rerun `screenshot.mjs` reading only its text report (JavaScript errors, invisible text, horizontal scroll, fonts) and `check.py` on the new `text.txt`, and publish. No second round on the images: if the report still flags something, fix it and say so. Add `--technical-reader` to `check.py` when the reader knows the jargon.
8. **Publish** with a short name as title, a one-sentence description and an icon. For a new version, update the same page (same file or URL) instead of creating another. If the page goes to a partner or a client for review, offer per-section comments where the platform supports them (`references/patterns.md`, component 4.12). In the reply: the link, what it contains in two lines, and the claims the user must confirm, if any. If you cannot publish from this environment, save the HTML file and say so; do not silently fall back to another format.

## The section contract

Every section has these parts, in this order:

1. **Claim title**: a sentence with a subject and a verb that states the conclusion of the section. “The task closes as soon as the call ends”, “Every email arrives with a reply already drafted”. Not a label (“The process”, “Overview”), and no eyebrow above it.
2. **Figure**: the visual form of that concept, with a caption that says what to look at: what the chart counts, what the colors mean, which period and which total.
3. **Explanation**: one or more paragraphs on what the figure shows, why it happens and what changes for the reader, with a concrete example. Numbers live inside sentences.
4. **Detail on demand** (when needed): `<details>` for long lists, a “?” attached to the step of the flow that explains why, links to every object mentioned (CRM records, emails, workflows, sources) with readable text, never a bare ID.

The page opens with its name (or the thesis in one or two sentences), then two to four sentences of context (who, what, why now, on which data, what is below), then the figure of the whole picture. Big numbers in the opening only if they are the point of the page: at most three, each with a sentence saying what is counted, the period and the base. Never a slogan number (“Always”, “100%”), an intermediate figure, or a hero one screen tall.

## The budget, when the page explains

- **One figure per section**, almost always. A text-only section needs a reason.
- **At least one interactive or animated element that does a job**: a guided tour of a process, today and proposed on the same figure, a “what if” slider, a dot traveling along the flow, a “?” on the steps, a counter that rises once. If the whole page has none, say why in your reply.
- **Works at 390 px**: diagrams re-flow vertically (never sideways scrolling as the only way to read them), every hover has a tap equivalent, text never sits on animation that lowers its contrast.
- **Complete at rest**: everything meant to be read is visible without scrolling into it or waiting for an animation; the first screen is what the preview and the person who gets the link will see.

## What never goes in

| Never | Instead |
|---|---|
| References to the working session and the process: “as discussed”, “option B”, “D4”, “v3”, “the harness”, “the fix”, node names, branches, tickets, “to be verified”, the date the data was read, open questions that only concern you, things already fixed | The sentence the reader needs, with the concept in their words. Cutting rule: **drop the justification, keep the sentence to say** |
| Labels and codes invented during the work | The name a person would use talking to a colleague, or an explanation at first use |
| AI formulas: “it's not X, it's Y”, “three steps, one platform”, tricolons, “X, explained”, “here's why”, em dashes as a habit | A direct sentence with the reason. Full list with rewrites in `references/writing.md` |
| Telegraphic lists of numbers and codes | Complete sentences with subject, verb and context |
| Inferred facts written as certain; promises about work nobody agreed to | Ask the user first; illustrative tone (“we could”, “it would work like this”) when the work is not decided |
| AI-looking design: eyebrows, rows of number tiles, identical cards with an icon each, boxes used to break up text, scattered small tracked capitals, emoji, purple gradients, cream and terracotta, italic serif display with a default grotesque | Hierarchy from type and space, real tables and charts, one accent, the brand or a direction from the subject |
| Neutral text that follows the system theme when a brand was expected | The brand built in HTML (`references/brand-and-direction.md`) |
| Personal data of third parties (leads, contacts, candidates) in clear | Counts, anonymous cases, or a link to the record without copying its data |

## Mistakes that happen without meaning to

| Mistake | Do this |
|---|---|
| A diagram of identical boxes, Mermaid style | A flowchart drawn in the page's style: main path highlighted, arrows with a verb, the human step emphasized, side branches quieter (`references/visual-forms.md`) |
| A static page where the concept is a sequence or a “what if” | Guided tour, today/proposed toggle, simulator (`references/motion-and-interaction.md`) |
| A highlighted number without period or total; totals that do not add up | Period and base in the same sentence; if the sum does not add up, explain the gap |
| An effect that replaces information (endless scroll, decorative 3D) | One authored moment, the rest quiet; text readable without finishing the animation |
| A chart without readable legend, colors unexplained | Direct labels on the series, a caption saying what bars and colors count |
| The client version contains your kitchen | Reread with the reader card: whatever they do not know and do not need goes out |
| Changing format by copying the same layout | Reorganize for the new format; figures stay next to their paragraph |

## Files

- `references/page-contract.md`: the platform rules for a claude.ai artifact (CSP, skeleton, themes, phone) for environments without `artifact-design`.
- `references/writing.md`: writing for a cold reader, claim titles, numbers, AI formulas with rewrites (English and Italian), what to keep out, links, language.
- `references/visual-forms.md`: which form for which concept, styled and responsive flowcharts, the real thing rebuilt in HTML, charts.
- `references/motion-and-interaction.md`: when to move things, animator curves and timing, libraries with verified URLs, twelve tested recipes.
- `references/presentations.md`: pages shown in a call; tested engine with scroll reading plus a “Present” mode, speaker notes, staging lessons from a public artifact.
- `references/brand-and-direction.md` and `references/brands/`: how to choose between the recipient's brand, the author's brand or a direction from the subject, and where to record your own brands.
- `references/patterns.md`: the recipe shared by strong pages, writing examples, reusable components.
- `references/sources.md`: anti-slop checklist, skills and kits this one builds on, galleries and catalogs, credits.
- `scripts/check.py`: text and page rules (AI formulas in English and Italian, session jargon, em dashes, eyebrows, figures per section, interactivity, CDN, reduced motion).
- `scripts/screenshot.mjs`: desktop and phone screenshots, light and dark, under the artifact CSP; horizontal scroll, invisible text, JavaScript errors, fonts; saves the visible text for `check.py`.
