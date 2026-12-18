# Evals

Two realistic requests used to check that the skill changes the result. Both are fictional. The session notes deliberately contain working-session jargon (versions, option letters, decision codes, node names) to tempt the agent into leaking it.

## How to run them

1. **Baseline.** In a fresh agent without this skill installed (or with an instruction not to load it), give the scenario file and ask for the artifact, writing the HTML to a file instead of publishing it.
2. **With the skill.** Same prompt in a fresh agent, with the skill installed. If the agent runs as a subagent inside an existing session, tell it explicitly to load `artifact-dataviz`: subagents tend to pick only the built-in skills they know.
3. **Measure both pages** with the bundled scripts, from `skills/artifact-dataviz/`:
   ```bash
   node scripts/screenshot.mjs page.html out/ --reduced
   python3 -I scripts/check.py page.html --text out/text.txt
   ```
4. **Compare** on the criteria below, and look at the first screen and two slices of each page.

## Criteria

| Criterion | What good looks like |
|---|---|
| Explanatory text | Complete paragraphs next to every figure (check.py reports the word count) |
| Figures | One per section, almost always |
| Interaction | At least one element that does a job (tour, toggle, slider, “?”) |
| The real thing | The actual email and its draft, or the actual quote, rebuilt in HTML |
| Session jargon | None of: v3, option B, D4, node names, harness, threshold values for a non-technical reader |
| Inferred facts | Not written as certain; listed as questions for the user |
| AI formulas and dashes | None |
| Phone | Diagrams re-flow vertically; no sideways scrolling |
| Titles | Claims with a subject and a verb |

## Results of the first run (2026-12-03)

Measured with the first, Italian-language version of the skill, on the same two scenarios in Italian. The rules are the same in this English version.

| | Without the skill | With the skill |
|---|---|---|
| Explanatory text | 366 and 611 words | 1,331 and 1,156 words |
| Figures | 2 and 2 | 7 and 6 |
| Interaction | none | 9 to 28 controls: guided tours, “?” on steps, simulators, presentation mode |
| The real thing | no | yes: the email and its draft, the quote request and the draft quote |
| Inferred facts | written as certain in one page | turned into questions for the user |
| Session jargon, AI formulas, dashes | none | none |

The baseline pages were already clean on wording; the gap was visual and interactive, plus inferred facts.
