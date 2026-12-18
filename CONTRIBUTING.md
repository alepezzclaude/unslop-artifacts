# Contributing to unslop-artifacts

Public repository of the `unslop-artifacts` skill: show-and-tell for any presentable output (HTML pages and artifacts, documents, slide decks, infographics, canvas).

## Structure
- `skills/unslop-artifacts/`: the skill (Agent Skills format). `SKILL.md` stays under 500 lines; references are one level deep.
- `.claude-plugin/`: `plugin.json` and `marketplace.json` (plugin at the repository root, `"source": "./"`). Entry name and manifest name must stay identical.
- `evals/`: test scenarios, method, results.
- Bilingual: the procedure is in English; the Italian writing rules are in `references/writing-it.md` (written in Italian) and mirrored by the `it_rules` block of `scripts/check.py`. Change both together. `README.it.md` mirrors `README.md`.
- `NOTICE`: third-party credits. Update it whenever material from another project is adapted.

## Rules
- Public repository: no personal data, client names, client figures, private links or local paths, in files or in commit messages. Examples use the fictional cases Harbor Travel and Oakline Windows.
- No em dash or en dash characters in any file (the skill bans them in pages, the repository follows its own rule).
- Library versions and CDN URLs are verified before they are written, with the date.
- Every code recipe is tested in a headless browser with `scripts/screenshot.mjs` before it is published; `scripts/check.py` changes are tested on an HTML page, a .docx, a .pptx and a .md file.

## Before every release
```bash
claude plugin validate .
claude plugin validate . --profile directory
python3 -I skills/unslop-artifacts/scripts/check.py <a test page> --text <out>/text.txt
grep -rnP "\x{2014}|\x{2013}" . --include=*.md --include=*.py --include=*.mjs --include=*.json   # must print nothing
```
Bump the version in `.claude-plugin/plugin.json`, `SKILL.md` metadata and `CHANGELOG.md` together.

## Directory rules
The repository root is the plugin, and the Claude plugin directory reads every file in it. Keep agent instruction files (`CLAUDE.md`, `AGENTS.md`) out of git, and keep the scripts free of environment variables and network calls: they take options on the command line.
