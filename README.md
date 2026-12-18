# unslop-artifacts

*Leggi in italiano: [README.it.md](README.it.md)*

A skill for AI agents that make **presentable outputs that show and tell**: HTML pages and artifacts, documents and reports, slide decks, infographics and carousels, chat previews and canvases. Every important idea gets a visual form *and* a complete written explanation next to it, written for a reader who never saw the conversation that produced it.

It works in **English and Italian**, and it follows the open [Agent Skills](https://agentskills.io) format, so it works with Claude Code, claude.ai, Codex, ChatGPT, GitHub Copilot, Gemini CLI, Antigravity, Cursor and the other agents that read skills. It also installs as a Claude Code plugin.

## Why

Agent-made presentations, reports and pages fail in two opposite ways. Some are walls of text, others are decoration that nobody can interpret. They leak the working session ("as discussed", "option B", "v3"), use the formulas readers now recognize as generated ("it's not X, it's Y", tricolons, em dashes everywhere), state inferred facts as certain, and look like every other AI output. This skill gives the agent a procedure that produces something else: work that a person who did not follow the project can read and understand, on a phone, in a meeting or on paper.

## English and Italian

AI-generated text gives itself away differently in each language. English has plenty of guides and skills that teach agents to avoid "delve", "it's not X, it's Y" and em dashes everywhere; Italian has almost none, and Italian written by a model has tells of its own: calques from English ("giocare un ruolo chiave", "andiamo a vedere", "fare senso"), stock openings and closings ("In un mondo in cui...", "In sintesi"), bureaucratic phrasing, Title Case headings, dashes that Italian rarely uses, wrong accents.

This skill handles both in one place. The procedure, the section contract and the design rules are the same in every language; the writing rules come in two versions: `references/writing.md` for English and `references/writing-it.md`, written in Italian, for Italian. The checker detects the language of the text and applies the right set of rules.

## What the agent does with it

- Writes a **reader card** and a **fact inventory** before anything else, so the output explains what the reader does not know, and asks about inferred claims instead of inventing them.
- **Chooses the medium** from how the output will be used (page, document, deck, infographic, chat preview), and rebuilds the layout when the same content goes into several media.
- Plans the output as an **argument**: claim titles, one figure per section or slide, an explanation for each figure, details on demand.
- Shows **the real thing** (the email and the draft it produces, the quote, the message), rebuilt in the medium.
- Picks the visual form from the concept: styled flowcharts that re-flow on phones, unit charts, before/after on the same figure, "what if" sliders in pages and scenario tables in static media, native editable charts in decks and documents.
- In HTML, adds motion and interaction only where they do a job, with **twelve tested recipes** (guided tour, a dot traveling along a flow, scrollytelling that does not break when scrolling back, count-ups, tooltips on steps, p5.js, shaders, three.js), animator-style curves, and a tested **"Present" mode** that turns a page into slides with speaker notes.
- Applies the recipient's **brand** or a direction taken from the subject, and avoids the current AI looks.
- Runs **checks**: a text check for HTML, Word, PowerPoint and Markdown files (AI formulas and calques in English and Italian, with the language detected automatically, session jargon, dashes, label titles, sections or slides without figures, slides without speaker notes), and screenshots of HTML pages on desktop and phone, light and dark.

## Results

Two realistic requests, made by a fresh agent without and with the skill (details and method in [`evals/`](evals/)). These first measurements were taken with the original Italian-language version of the skill on HTML pages, on the same scenarios in Italian; this version has the same rules.

| | Without the skill | With the skill |
|---|---|---|
| Explanatory text | 366 and 611 words | 1,331 and 1,156 words |
| Figures | 2 and 2 | 7 and 6 |
| Interaction | none | 9 to 28 controls: guided tours, "?" on steps, simulators, presentation mode |
| The real thing (email and draft, quote) | no | yes |
| Inferred facts | written as certain in one page | listed as questions for the user |

## Install

Install paths come from each product's documentation, checked on 2026-12-18. Only the Claude Code plugin install has been tested end to end so far.

| Agent | How |
|---|---|
| **Claude Code** | As a plugin: `/plugin marketplace add alepezzclaude/unslop-artifacts`, then `/plugin install unslop-artifacts@unslop-artifacts` (invoked as `/unslop-artifacts:unslop-artifacts`). Or copy `skills/unslop-artifacts` into `~/.claude/skills/` |
| **claude.ai and Claude apps** | Customize, Skills, Add, Upload skill: a ZIP with the `unslop-artifacts` folder at its top level. Or Plugins, Add marketplace, `alepezzclaude/unslop-artifacts`. Code execution must be on |
| **Codex** (CLI, IDE, ChatGPT desktop app) | `$skill-installer install https://github.com/alepezzclaude/unslop-artifacts/tree/main/skills/unslop-artifacts`, or `codex plugin marketplace add alepezzclaude/unslop-artifacts`, or copy the folder into `~/.agents/skills/` |
| **ChatGPT** (web) | Plugins, Skills, Add, Upload from your computer (the same ZIP). Personal skills are documented for Business, Enterprise, Healthcare and Edu plans. Scripts do not run in standard Chat; the rules still apply |
| **GitHub Copilot** (CLI, VS Code) | `gh skill install alepezzclaude/unslop-artifacts unslop-artifacts`, or copy the folder into `~/.copilot/skills/` or `~/.agents/skills/` |
| **Gemini CLI** | `gemini skills install https://github.com/alepezzclaude/unslop-artifacts --path skills/unslop-artifacts` |
| **Gemini app** | Skills page, upload the ZIP (web or Mac app). If the upload refuses the `.mjs` script, upload the folder without `scripts/` |
| **Antigravity, Cursor, Amp, OpenCode, goose, Devin and others** | Copy the folder into `~/.agents/skills/` (user) or `.agents/skills/` (project), the folder most agents read. Antigravity also takes `agy plugin install https://github.com/alepezzclaude/unslop-artifacts` |
| **Any agent, with the skills CLI** | `npx skills add alepezzclaude/unslop-artifacts -g` ([skills.sh](https://skills.sh); it detects the agents you have) |

To make the ZIP for the upload-based apps:

```bash
git clone https://github.com/alepezzclaude/unslop-artifacts.git
cd unslop-artifacts/skills && zip -r ../unslop-artifacts.zip unslop-artifacts
```

After installing, just ask for the output ("make a one-page explainer of this automation for the client", "turn these notes into a deck for Thursday's call"); agents load the skill when the request matches its description.

## What the scripts do

Both scripts are optional; the skill works without them. They run only on your machine.

- `scripts/check.py` (Python 3, standard library only) reads the file you pass it (`.html`, `.docx`, `.pptx`, `.md`, `.txt`) and prints a report. It does not write files or use the network.
- `scripts/screenshot.mjs` (Node 22 or later, no dependencies) copies your HTML page to a temporary folder, starts a local headless Chrome or Chromium with remote debugging on a random localhost port, takes screenshots and saves them, plus the page's visible text, in the folder you choose. The page itself may load the fonts and libraries it references from public CDNs. Nothing else is sent anywhere. Pass `--chrome=<path>` to choose the browser. It reads no environment variables.
- Rendering documents and decks to images, when you want to look at them, uses LibreOffice and `pdftoppm` if you have them (`references/formats.md`, section 7).

## Requirements

- For the rules alone: nothing.
- For the checks: Python 3; for HTML screenshots, Node 22 or later and Chrome or Chromium; for document and deck previews, LibreOffice and poppler-utils.
- Format tools your agent already has are used when available: for Claude artifacts the built-in `artifact-design`, `dataviz` and `artifact-diagramming` skills, for Office files `docx` and `pptx` skills or libraries. Without them the skill falls back to its own notes (`references/page-contract.md`, `references/formats.md`).

## Make it yours

- **Brands.** Copy `references/brands/_template.md` to `references/brands/<your-brand>.md` and fill it from the brand's own sources. The skill uses it when an output goes to that client or presents your own work.
- **House rules.** Add your own corrections to `SKILL.md` ("What never goes in") or to `references/writing.md`. The precedence list in `SKILL.md` says which rule wins when two conflict.

## Layout

```
.claude-plugin/          plugin and marketplace manifests (Claude Code, claude.ai, ChatGPT desktop, skills CLI)
skills/unslop-artifacts/
  SKILL.md               the procedure, the section contract, the budget, what never goes in
  agents/openai.yaml     display name and default prompt for Codex and ChatGPT
  references/            formats, page contract, writing (English) and writing-it (Italian), visual forms, motion and interaction,
                         presentations, brand and direction, patterns, sources
  scripts/               check.py and screenshot.mjs
evals/                   two test scenarios, how to run them, first results
tools/                   builds the edition for the Claude plugin directory (branch `directory`, without scripts)
```

## Credits

This skill builds on the work of others, credited in [`NOTICE`](NOTICE) and [`references/sources.md`](skills/unslop-artifacts/references/sources.md): motion-kit by Hugh Phan (MIT), taste-skill by Leonxlnx (MIT), unslop by Damir Sokolovsky (CC BY 4.0), Impeccable by Paul Bakaus (Apache 2.0), and the explorable-explanations tradition of Bret Victor and Nicky Case. It is an independent project, not affiliated with those authors.

## License

MIT, see [`LICENSE`](LICENSE). Third-party notices in [`NOTICE`](NOTICE). Privacy: [`PRIVACY.md`](PRIVACY.md). Contributing: [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## In italiano

La documentazione completa in italiano è in [README.it.md](README.it.md).
