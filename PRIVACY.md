# Privacy

unslop-artifacts is a set of instructions and two optional local scripts. It collects no data, has no server and sends nothing to its author or to anyone else.

- The instructions (`SKILL.md` and `references/`) are read by your AI agent like any other text.
- `scripts/check.py` reads the file you pass it and prints a report on your screen. It does not write files or use the network.
- `scripts/screenshot.mjs` opens your HTML page in a local headless Chrome or Chromium and saves screenshots in the folder you choose. The page itself may load the fonts and libraries it references from public CDNs, as it would in any browser. The script reads no environment variables, credentials or other files.

What your agent does with your content is governed by the agent's own privacy terms.

Questions: open an issue at https://github.com/alepezzclaude/unslop-artifacts/issues.
