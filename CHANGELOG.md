# Changelog

## 1.1.0 (2026-12-18)

- Bilingual: new `references/writing-it.md`, written in Italian, with the AI tells specific to Italian (calques from English, stock openings and closings, bureaucratic phrasing, typography, forms of address); `check.py` detects the language (`--lang` to force it) and applies the Italian checks; `README.it.md`.
- Renamed from `artifact-dataviz` to `unslop-artifacts`; the repository moved to `alepezzclaude/unslop-artifacts`.
- The skill now covers any presentable output: HTML pages and artifacts, documents and reports, slide decks, infographics and carousels, canvases, Markdown destinations. New `references/formats.md` (choosing the medium, what replaces interaction in static media, building and checking each format).
- `SKILL.md`: medium step in the procedure, section contract and budget valid for every medium, filler slides added to what never goes in, agent-neutral wording.
- `scripts/check.py` reads `.docx`, `.pptx`, `.md` and `.txt` too: copy rules for all, sections or slides without a figure, slides without speaker notes, filler titles; fixes for Markdown code blocks and a few false positives.
- Chat previews section rewritten for today's ChatGPT (code block previews, Pages, Slides, Sites) and other assistants' panels.
- `agents/openai.yaml` with display name and default prompt for Codex and ChatGPT.
- Ready for the Claude plugin directory: `screenshot.mjs` takes the browser path as `--chrome=<path>` and reads no environment variables; maintainer notes moved from `CLAUDE.md` to `CONTRIBUTING.md`; `PRIVACY.md` and privacy, support and documentation links in `plugin.json`.
- README: install paths for Claude Code, claude.ai, Codex, ChatGPT, Copilot, Gemini, Antigravity and the agents that read `~/.agents/skills`; what the scripts do.

## 1.0.0 (2026-12-18)

First public release.

- `SKILL.md`: reader card, fact inventory, outline as an argument, the section contract, the figure and interaction budget, what never goes in, precedence between rules.
- References: page contract, writing (English and Italian AI formulas), visual forms, motion and interaction with twelve tested recipes, presentations with a tested “Present” mode, brand and direction with a brand template, patterns and components, sources and credits.
- Scripts: `screenshot.mjs` (desktop and phone, light and dark, artifact CSP, layout and font checks, visible text export) and `check.py` (copy and page rules).
- Evals: two scenarios and first results.
