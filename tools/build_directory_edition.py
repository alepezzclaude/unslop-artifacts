#!/usr/bin/env python3
"""Builds the Claude plugin directory edition of unslop-artifacts into a folder.

    python3 tools/build_directory_edition.py <out-dir>

The directory accepts scripts only from verified organizations, so this edition is the same
plugin without skills/unslop-artifacts/scripts/: the steps that run the scripts become manual
checks, and a short README replaces the install table. Every replacement must match exactly:
when the source text changes, the build stops and names the line to update here.
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = "skills/unslop-artifacts"
FULL = "https://github.com/alepezzclaude/unslop-artifacts"

REPLACE = {
    f"{SKILL}/SKILL.md": [
        ("compatibility: Works with any agent that reads Agent Skills. The optional check scripts need Python 3, and Node 22+ with Chrome or Chromium; rendering documents and decks to images uses LibreOffice when available.",
         "compatibility: Works with any agent that reads Agent Skills. Rendering documents and decks to images uses LibreOffice when available."),
        ("""8. **Check, one round.** Paths are relative to this skill's directory.
   - HTML: `node scripts/screenshot.mjs page.html <out-dir> --reduced`, then `python3 -I scripts/check.py page.html --text <out-dir>/text.txt`. Look at the first screen and two or three slices (desktop light, phone dark).
   - Documents, decks, Markdown: `python3 -I scripts/check.py file.docx` (also `.pptx`, `.md`, `.txt`), then render to PDF or images (`references/formats.md`, section 7) and look at a few pages or slides.
   - Fix everything in one pass, rerun only the text reports, and deliver. No second round on the images: if a report still flags something, fix it and say so. Add `--technical-reader` to `check.py` when the reader knows the jargon.""",
         f"""8. **Check, one round.**
   - HTML: look at the page at desktop width and at 390 px, in light and dark theme when it has both, with the browser console open: no errors, no horizontal scroll, no text left invisible, the first screen complete.
   - Documents, decks, Markdown: render to PDF or images (`references/formats.md`, section 7) and look at the first page or slide and two or three others.
   - Text: reread it against "What never goes in" and section 5 of `references/writing.md` (for Italian, section 10 of `references/writing-it.md`): AI formulas, session references, dashes, label titles, fragments. Count the sections or slides without a figure and the slides without speaker notes.
   - Fix everything in one pass and deliver. No second round: if something is still off, say so. The full edition on GitHub ({FULL}) adds two scripts that automate these checks."""),
        ("""- `scripts/check.py`: copy and structure rules for HTML, `.docx`, `.pptx`, `.md` and `.txt` (AI formulas and calques in English and Italian, language detected automatically, session jargon, em dashes, label titles, figures, interactivity, platform rules for HTML).
- `scripts/screenshot.mjs`: for HTML, desktop and phone screenshots in light and dark under the artifact CSP; horizontal scroll, invisible text, JavaScript errors, fonts; saves the visible text for `check.py`.""",
         f"- Automated checks (a text checker and a screenshot tool) are in the full edition on GitHub, {FULL}; this edition uses the manual check of step 8."),
    ],
    f"{SKILL}/references/writing.md": [
        (" `scripts/check.py` flags technical terms; add the `--technical-reader` option only when the reader really knows the jargon.",
         " Skip the aside only when the reader really knows the jargon."),
        (" `scripts/check.py` catches most of them, but reread the text by hand anyway.",
         " Reread the text looking for each of them."),
    ],
    f"{SKILL}/references/writing-it.md": [
        ("`python3 -I scripts/check.py file` riconosce le formule, i calchi, le aperture e le chiusure di questa guida, il maiuscolo a ogni parola nei titoli, «E'» e gli accenti sbagliati più comuni; quando il testo è in italiano lo rileva da solo (o si forza con `--lang it`). Le segnalazioni vanno rilette a mano: alcune espressioni sono corrette in un contesto preciso.",
         "Rileggi il testo cercando le formule, i calchi, le aperture e le chiusure di questa guida, il maiuscolo a ogni parola nei titoli, «E'» e gli accenti sbagliati più comuni. Alcune espressioni sono corrette in un contesto preciso: decidi caso per caso."),
    ],
    f"{SKILL}/references/sources.md": [
        ("Read it before publishing, together with the output of `scripts/check.py`.", "Read it before publishing."),
    ],
    f"{SKILL}/references/motion-and-interaction.md": [
        ("- `node scripts/screenshot.mjs page.html <folder> --reduced`: no JavaScript errors,",
         "- The page at desktop width and at 390 px, with the browser console open, and once more with reduced motion turned on: no JavaScript errors,"),
        ("- Look at `phone-light-0-first-screen.png` and `phone-reduced-*.png`: the page makes sense when nothing moves.",
         "- The first screen on a phone, and the whole page with reduced motion: the page makes sense when nothing moves."),
    ],
    f"{SKILL}/references/page-contract.md": [
        ("; `scripts/screenshot.mjs` adds a skeleton when the file has none.", "."),
    ],
    f"{SKILL}/references/formats.md": [
        ("; the CDN and frame limits then become recommendations, and `scripts/check.py --standalone` checks it accordingly.",
         "; the CDN and frame limits then become recommendations."),
        ("1. **Text**: `python3 -I scripts/check.py file.docx` (also `.pptx`, `.md`, `.txt`). It extracts the text and checks AI formulas, session jargon, dashes, label titles and fragment-only lists; for decks it also counts slides without any figure and slides without speaker notes.",
         "1. **Text**: reread it for AI formulas, session jargon, dashes, label titles and fragment-only lists; for decks, also count the slides without any figure and the slides without speaker notes."),
    ],
}

ALLOWED = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]).resolve()
    if out == ROOT or ROOT in out.parents and out.parent == ROOT and out.name in ("skills", ".claude-plugin"):
        sys.exit("refusing to write over the source")
    out.mkdir(parents=True, exist_ok=True)
    for p in out.iterdir():
        if p.name != ".git":
            shutil.rmtree(p) if p.is_dir() else p.unlink()

    (out / ".claude-plugin").mkdir()
    for f in ("plugin.json", "icon.png"):
        shutil.copy2(ROOT / ".claude-plugin" / f, out / ".claude-plugin" / f)
    shutil.copytree(ROOT / SKILL, out / SKILL, ignore=shutil.ignore_patterns("scripts", "__pycache__"))
    for f in ("LICENSE", "NOTICE"):
        shutil.copy2(ROOT / f, out / f)
    shutil.copy2(ROOT / "tools" / "directory-README.md", out / "README.md")

    for rel, pairs in REPLACE.items():
        p = out / rel
        text = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if text.count(old) != 1:
                sys.exit(f"{rel}: expected exactly one match for:\n  {old[:120]}")
            text = text.replace(old, new)
        p.write_text(text, encoding="utf-8")

    problems = []
    for p in sorted(out.rglob("*")):
        if ".git" in p.relative_to(out).parts or p.is_dir():
            continue
        rel = p.relative_to(out)
        if p.suffix.lower() not in ALLOWED and p.name not in ("LICENSE", "NOTICE"):
            problems.append(f"{rel}: file type not accepted by the directory")
        if p.suffix.lower() in ALLOWED - {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"} or p.name in ("LICENSE", "NOTICE"):
            text = p.read_text(encoding="utf-8")
            if text.startswith("#!"):
                problems.append(f"{rel}: starts with #!")
            for n, line in enumerate(text.splitlines(), 1):
                if re.search(r"scripts/|check\.py|screenshot\.mjs|\bpython3?\s|\bnode\s+\S+\.m?js", line):
                    problems.append(f"{rel}:{n}: points to a script: {line.strip()[:100]}")
    if problems:
        sys.exit("Directory edition not clean:\n" + "\n".join(problems))
    print(f"Directory edition built in {out}")


if __name__ == "__main__":
    main()
