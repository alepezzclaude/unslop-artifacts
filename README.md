# artifact-dataviz

A skill for AI agents that build **show-and-tell HTML pages**: explainers, reports, client proposals and concept presentations where every important idea gets a visual form *and* a complete written explanation next to it.

It was written for Claude artifacts (single-page HTML published on claude.ai) and works for any self-contained HTML page. It follows the [Agent Skills](https://agentskills.io) format and installs as a Claude Code plugin.

## Why

Agent-made pages fail in two opposite ways. Some are walls of text, others are decoration that nobody can interpret. They also leak the working session (“as discussed”, “option B”, “v3”), use the formulas readers now recognize as generated (“it's not X, it's Y”, tricolons, em dashes everywhere), and state inferred facts as certain. This skill gives the agent a procedure that produces something else: a page that a person who never saw the conversation can read on their phone and understand.

## What the agent does with it

- Writes a **reader card** and a **fact inventory** before any markup, so the page explains what the reader does not know, and asks about inferred claims instead of inventing them.
- Plans the page as an **argument**: claim titles, one figure per section, a paragraph that explains each figure, details on demand.
- Shows **the real thing** (the email and the draft it produces, the quote, the message), rebuilt in HTML.
- Chooses the visual form from the concept: styled flowcharts that re-flow on phones, waffle charts, before/after on the same figure, explorable “what if” sliders.
- Adds motion and interaction only where they do a job, with **twelve tested recipes** (guided tour, a dot traveling along a flow, scrollytelling that does not break when scrolling back, count-ups, tooltips on steps, p5.js, shaders, three.js) and animator-style curves instead of preset easing.
- Adds a **“Present” mode** when the page will be shown in a call: the page still reads by scrolling and becomes a slide deck with speaker notes at the press of a button.
- Applies the recipient's **brand** or a direction taken from the subject, and avoids the current AI looks.
- Runs two **check scripts**: screenshots on desktop and phone in light and dark theme under the claude.ai artifact CSP, and a text check for AI formulas (English and Italian), session jargon, dashes, eyebrows, sections without figures and missing interaction.

## Results

Two realistic requests, made by a fresh agent without and with the skill (details and method in [`evals/`](evals/)). These first measurements were taken with the original Italian-language version of the skill, on the same scenarios in Italian; this English version has the same rules.

| | Without the skill | With the skill |
|---|---|---|
| Explanatory text | 366 and 611 words | 1,331 and 1,156 words |
| Figures | 2 and 2 | 7 and 6 |
| Interaction | none | 9 to 28 controls: guided tours, “?” on steps, simulators, presentation mode |
| The real thing (email and draft, quote) | no | yes |
| Inferred facts | written as certain in one page | listed as questions for the user |

## Install

### Claude Code, as a plugin

```
/plugin marketplace add Alessandro-Pezzano/artifact-dataviz
/plugin install artifact-dataviz@artifact-dataviz
```

The same from a terminal: `claude plugin marketplace add Alessandro-Pezzano/artifact-dataviz`, then `claude plugin install artifact-dataviz@artifact-dataviz`. As a plugin skill it is invoked as `/artifact-dataviz:artifact-dataviz`, and the agent also loads it on its own when you ask for an artifact.

### Claude Code, as a personal skill

Copy the skill folder into your skills directory:

```bash
git clone https://github.com/Alessandro-Pezzano/artifact-dataviz.git
cp -r artifact-dataviz/skills/artifact-dataviz ~/.claude/skills/
```

### Other agents

With the [skills CLI](https://skills.sh): `npx skills add https://github.com/Alessandro-Pezzano/artifact-dataviz --skill artifact-dataviz`. Agents that support the Agent Skills format can load the `skills/artifact-dataviz` folder from their own skills directory.

### claude.ai

Zip the `skills/artifact-dataviz` folder and upload it as a custom skill, following Anthropic's guide [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude). The check scripts need a computer with Node and Python, so on claude.ai the agent follows the rules without running them.

## Requirements

- For the rules alone: nothing.
- For the check scripts: Python 3, Node 22 or later, and Chrome or Chromium. `screenshot.mjs` looks for a Playwright download and the usual Chrome locations on Linux, macOS and Windows; set `CHROME_PATH` to point it at a specific browser.
- Claude's built-in skills `artifact-design`, `dataviz` and `artifact-diagramming` are used when your environment provides them (Claude Code with artifacts, claude.ai). Without them, the skill falls back to its own summary of the platform rules in `references/page-contract.md`.

## Make it yours

- **Brands.** Copy `references/brands/_template.md` to `references/brands/<your-brand>.md` and fill it from the brand's own sources. The skill uses it when a page goes to that client or presents your own work.
- **House rules.** Add your own corrections to `SKILL.md` (“What never goes in”) or to `references/writing.md`. The precedence list in `SKILL.md` says which rule wins when two conflict.

## Layout

```
.claude-plugin/          plugin and marketplace manifests for Claude Code
skills/artifact-dataviz/
  SKILL.md               the procedure, the section contract, the budget, what never goes in
  references/            page contract, writing, visual forms, motion and interaction,
                         presentations, brand and direction, patterns, sources
  scripts/               screenshot.mjs and check.py
evals/                   two test scenarios, how to run them, first results
```

## Credits

This skill builds on the work of others, credited in [`NOTICE`](NOTICE) and [`references/sources.md`](skills/artifact-dataviz/references/sources.md): motion-kit by Hugh Phan (MIT), taste-skill by Leonxlnx (MIT), unslop by Damir Sokolovsky (CC BY 4.0), Impeccable by Paul Bakaus (Apache 2.0), and the explorable-explanations tradition of Bret Victor and Nicky Case.

## License

MIT, see [`LICENSE`](LICENSE). Third-party notices in [`NOTICE`](NOTICE).

---

## In italiano

`artifact-dataviz` è una skill per agenti AI che costruiscono pagine HTML “show and tell”: spiegazioni, report, proposte per clienti e presentazioni in cui ogni concetto ha una forma visiva e, accanto, una spiegazione scritta per intero. È nata per gli artifact di Claude e funziona per qualunque pagina HTML singola. La skill è in inglese; il controllo dei testi riconosce le formule da AI sia in inglese sia in italiano, e le regole di scrittura hanno una sezione dedicata alle pagine in italiano. Per installarla segui le istruzioni qui sopra.
