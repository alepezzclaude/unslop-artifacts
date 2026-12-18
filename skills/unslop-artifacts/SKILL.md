---
name: unslop-artifacts
description: Use when producing any presentable output that explains, presents or reports something to a person who did not follow the work - HTML pages and artifacts, documents and reports (Word, Google Docs, PDF), slide decks (PowerPoint, Google Slides), infographics and carousels, chat previews and canvases. Typical content - explainers of processes, automations and AI agents, reports with numbers, client analyses and proposals, before/after comparisons, workflows, project status, presentations for a call. Works in English and Italian. Triggers include "make an artifact", "explain this visually", "more dataviz", "a deck / a report / an infographic for the client", "presentation", "flowchart", "visual report", "in our brand", "unslop this", "fammi un artifact", "presentazione per il cliente", "spiegalo visivamente", "infografica". Not for production websites and landing pages, or plain prose with no presentation goal.
license: MIT
compatibility: Works with any agent that reads Agent Skills. The optional check scripts need Python 3, and Node 22+ with Chrome or Chromium; rendering documents and decks to images uses LibreOffice when available.
metadata:
  author: Alessandro Pezzano
  version: "1.1.0"
---

# Unslop artifacts

A presentable output **shows and tells at the same time**: every important concept gets a visual form (a diagram, a chart, a real example, an interaction where the medium allows it) and, next to it, a complete written explanation that stands on its own for someone who never saw the conversation that produced it. This holds for a web page, a report, a slide deck, an infographic or a canvas. Readers reject both failure modes: text alone reads as a wall to skim, graphics without explanation read as decoration they cannot interpret. Cutting text is never the goal. The only text you cut is text that repeats what the figure already shows plainly, or what this particular reader already knows.

## Load first

- **The format tools your environment provides**, if any: for Claude artifacts the built-in `artifact-design` (page contract), `dataviz` (charts) and `artifact-diagramming` (diagrams); for Office files the `docx` and `pptx` skills or libraries; for a chat preview or canvas, the host's own rules. This skill sits on top of them and adds what they do not cover.
- **`references/formats.md`** whenever the output is not an HTML page, or when you are choosing the medium.
- Optional: the Refero MCP or the `refero-design` skill to find a visual direction when there is no brand; a final read of `references/sources.md` section 1 (anti-slop checklist). Do not run full website pipelines (taste-skill, Impeccable) for this work; their principles are already distilled here.

## When rules conflict

1. The user's own words in the request.
2. The brand of the recipient, or the author's own brand when the output presents the author's work (`references/brand-and-direction.md`).
3. The rules of this skill.
4. The general bans on AI-looking design (eyebrows, hero metrics, monospace as a costume, hairlines everywhere). Where a brand prescribes one of these (monospace for data, ruled tables), the brand wins.
5. The defaults of the platform or format skill.

## Procedure

1. **Reader card.** Five lines, kept out of the deliverable (an HTML comment, a scratch note): who reads (name and role); what they already know; what they do not know (everything that was born during the work: labels, options, codes, tests, numbered decisions); what they must understand or decide afterwards; tone and language (formal or informal address, commitment or illustration only, which language).
2. **Fact inventory.** List the claims the output will make, each with its source (notes, data, files, conversation). A claim you inferred does not go in as a fact: if it can be checked, check it; if not, ask the user before delivering. For every number: period, total, unit, and who measured or estimated it.
3. **Medium.** Use the one the user asked for. If they did not say, pick it from how the output will be used (`references/formats.md`): an HTML page when it is shared by link and benefits from interaction; a document when it will be edited, commented, signed or printed; a deck when it will be projected or presented; an infographic when it must travel as one image; a chat preview or canvas when the work happens inside that chat. When the same content goes into several media, keep the reader card, the facts and the argument, and rebuild the layout for each medium.
4. **Outline as an argument.** One line per section (or per slide, or per frame): *claim title → what you see → what you explain → detail on demand*. Choose the visual form from the concept (`references/visual-forms.md`). At least one section shows **the real thing**: the email and the draft it produces, the quote, the screen, the notification, the message.
5. **Text before layout**, in the reader's language, following `references/writing.md`; for an output in Italian also `references/writing-it.md`, which lists the AI tells specific to Italian. Then run the filters in "What never goes in".
6. **Visual direction and tokens**: the brand, or a direction taken from the subject. In HTML, write it into the `:root` block; in a document or deck, into the template's styles, theme colors and fonts.
7. **Build** following the section contract and the budget below, with the medium's notes in `references/formats.md`. In HTML, motion and interaction only where they do a job, with the recipes in `references/motion-and-interaction.md` (recipe 5.1 is the base of the others); if the page will be shown in a call, add the "Present" mode from `references/presentations.md`.
8. **Check, one round.** Paths are relative to this skill's directory.
   - HTML: `node scripts/screenshot.mjs page.html <out-dir> --reduced`, then `python3 -I scripts/check.py page.html --text <out-dir>/text.txt`. Look at the first screen and two or three slices (desktop light, phone dark).
   - Documents, decks, Markdown: `python3 -I scripts/check.py file.docx` (also `.pptx`, `.md`, `.txt`), then render to PDF or images (`references/formats.md`, section 7) and look at a few pages or slides.
   - Fix everything in one pass, rerun only the text reports, and deliver. No second round on the images: if a report still flags something, fix it and say so. Add `--technical-reader` to `check.py` when the reader knows the jargon.
9. **Deliver.** A short name as title. For a new version, update the same file or page instead of creating another. If the output goes to a partner or a client for review, offer the medium's comment tools (per-section comments on a published page, comments in a shared document or deck). In the reply: where it is, what it contains in two lines, and the claims the user must confirm, if any. If you cannot produce the requested medium in this environment, say so and propose the closest one; do not silently switch format.

## The section contract

A section is a part of a page, a chapter of a document, a slide or a frame of a carousel. Each has these parts, in this order:

1. **Claim title**: a sentence with a subject and a verb that states the conclusion. "The task closes as soon as the call ends", "Every email arrives with a reply already drafted". Not a label ("The process", "Overview"), and no eyebrow above it.
2. **Figure**: the visual form of that concept, with a caption that says what to look at: what the chart counts, what the colors mean, which period and which total.
3. **Explanation**: what the figure shows, why it happens and what changes for the reader, with a concrete example, in complete sentences. Numbers live inside sentences. On a slide, a short complete sentence on the slide and the full explanation in the speaker notes; on an infographic, a short complete sentence on the image and the rest in the caption or accompanying text.
4. **Detail on demand** (when needed): collapsible details, a "?" on a step, an appendix, a linked source, links to every object mentioned (CRM records, emails, workflows, sources) with readable text, never a bare ID.

The output opens with its name (or the thesis in one or two sentences), then two to four sentences of context (who, what, why now, on which data, what follows), then the figure of the whole picture. Big numbers in the opening only if they are the point: at most three, each with a sentence saying what is counted, the period and the base. Never a slogan number ("Always", "100%"), an intermediate figure, or an opening that fills a whole screen with nothing to read.

## The budget, when the output explains

- **One figure per section**, almost always. A text-only section needs a reason.
- **Something that makes a sequence or a "what if" visible.** In an HTML page, at least one interactive or animated element that does a job: a guided tour of a process, today and proposed on the same figure, a "what if" slider, a dot traveling along the flow, a "?" on the steps. In static media, its equivalent: a numbered strip of the steps, today and proposed side by side, a table of three scenarios, a build that reveals a slide step by step. If the output has none, say why in your reply.
- **Readable where it will be read**: a page at 390 px with diagrams that re-flow vertically; a slide readable from the back of the room; an infographic readable on a phone; a document that prints with each figure next to its paragraph.
- **Complete at rest**: everything meant to be read is visible without waiting for an animation or a click; the first screen, the first page, the first slide or frame is what a preview and a skimming reader will see.

## What never goes in

| Never | Instead |
|---|---|
| References to the working session and the process: "as discussed", "option B", "D4", "v3", "the harness", "the fix", node names, branches, tickets, "to be verified", the date the data was read, open questions that only concern you, things already fixed | The sentence the reader needs, with the concept in their words. Cutting rule: **drop the justification, keep the sentence to say** |
| Labels and codes invented during the work | The name a person would use talking to a colleague, or an explanation at first use |
| AI formulas: "it's not X, it's Y", "three steps, one platform", tricolons, "X, explained", "here's why", em dashes as a habit | A direct sentence with the reason. Full list with rewrites in `references/writing.md` |
| Telegraphic lists of numbers and codes; slides made of fragments | Complete sentences with subject, verb and context |
| Inferred facts written as certain; promises about work nobody agreed to | Ask the user first; illustrative tone ("we could", "it would work like this") when the work is not decided |
| AI-looking design: eyebrows, rows of number tiles, identical cards with an icon each, boxes used to break up text, scattered small tracked capitals, emoji, purple gradients, cream and terracotta, italic serif display with a default grotesque, stock icons on every slide | Hierarchy from type and space, real tables and charts, one accent, the brand or a direction from the subject |
| Unbranded output when a brand was expected | The brand applied in the medium (`references/brand-and-direction.md`) |
| Filler sections and slides: "Agenda", "Thank you", "Questions?", a summary that repeats the titles | Sections that each carry a claim |
| Personal data of third parties (leads, contacts, candidates) in clear | Counts, anonymous cases, or a link to the record without copying its data |

## Mistakes that happen without meaning to

| Mistake | Do this |
|---|---|
| A diagram of identical boxes, Mermaid style | A flowchart drawn in the output's style: main path highlighted, arrows with a verb, the human step emphasized, side branches quieter (`references/visual-forms.md`) |
| A static output where the concept is a sequence or a "what if" | In HTML: guided tour, today/proposed toggle, simulator (`references/motion-and-interaction.md`); elsewhere: the static equivalents in `references/formats.md` |
| A highlighted number without period or total; totals that do not add up | Period and base in the same sentence; if the sum does not add up, explain the gap |
| An effect that replaces information (endless scroll, decorative 3D, slide transitions for their own sake) | One authored moment, the rest quiet; text readable without finishing the animation |
| A chart without readable legend, colors unexplained, or pasted as a blurry screenshot | Direct labels on the series, a caption saying what bars and colors count; native, editable charts in documents and decks |
| The client version contains your kitchen | Reread with the reader card: whatever they do not know and do not need goes out |
| Changing medium by copying the same layout (a web page pasted into slides, a deck exported as a report) | Rebuild for the new medium; figures stay next to their paragraph |

## Files

- `references/formats.md`: choosing the medium, and what show-and-tell becomes in documents, slide decks, infographics, chat previews and canvases, and Markdown destinations; how to check each.
- `references/page-contract.md`: the platform rules for a claude.ai artifact (CSP, skeleton, themes, phone), for environments without `artifact-design`.
- `references/writing.md`: writing for a cold reader, claim titles, numbers, English AI formulas with rewrites, what to keep out, links, language.
- `references/writing-it.md`: the same for outputs in Italian, written in Italian: Italian AI formulas, calques from English, stock openings and closings, bureaucratic phrasing, Italian typography and forms of address.
- `references/visual-forms.md`: which form for which concept, styled and responsive flowcharts, the real thing rebuilt, charts.
- `references/motion-and-interaction.md`: for HTML, when to move things, animator curves and timing, libraries with verified URLs, twelve tested recipes.
- `references/presentations.md`: HTML pages shown in a call; tested engine with scroll reading plus a "Present" mode, speaker notes, staging lessons from a public artifact.
- `references/brand-and-direction.md` and `references/brands/`: how to choose between the recipient's brand, the author's brand or a direction from the subject, and where to record your own brands.
- `references/patterns.md`: the recipe shared by strong pages, writing examples, reusable components.
- `references/sources.md`: anti-slop checklist, skills and kits this one builds on, galleries and catalogs, credits.
- `scripts/check.py`: copy and structure rules for HTML, `.docx`, `.pptx`, `.md` and `.txt` (AI formulas and calques in English and Italian, language detected automatically, session jargon, em dashes, label titles, figures, interactivity, platform rules for HTML).
- `scripts/screenshot.mjs`: for HTML, desktop and phone screenshots in light and dark under the artifact CSP; horizontal scroll, invisible text, JavaScript errors, fonts; saves the visible text for `check.py`.
