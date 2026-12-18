#!/usr/bin/env python3
"""Check a show-and-tell output before delivering it.

Usage:  python3 -I check.py FILE [--text text.txt] [--technical-reader] [--standalone] [--lang en|it]

FILE can be an HTML page (.html), a Word document (.docx), a PowerPoint deck (.pptx), Markdown (.md)
or plain text (.txt). The copy rules apply to all of them; the platform rules (CSP, skeleton, themes,
reduced motion, interaction) only to HTML; decks also get a count of slides without a figure and
slides without speaker notes.

--text              HTML only: the visible text saved by screenshot.mjs (text.txt), which includes text
                    written by scripts (guided tours, simulators, language switchers). If omitted,
                    text.txt next to the page is used when present.
--technical-reader  skip the technical-jargon check (the reader knows the terms).
--lang en|it        the language of the output; detected from the text when omitted. Italian outputs also get
                    the checks of references/writing-it.md (calques from English, stock openings and closings,
                    bureaucratic phrasing, Title Case headings, wrong accents).
--standalone        HTML only: a standalone HTML file, not a claude.ai artifact: a doctype is fine and
                    the CDN allowlist rules become advice.

It reports:
  BLOCK   always fix (em/en dashes, emoji, eyebrows, broken platform rules)
  REVIEW  possible AI formulas, session jargon, label titles, missing figures or interaction:
          reread by hand, these are hints, not certain errors.
AI formulas are recognized in English and Italian. Exit code 1 if there is at least one BLOCK.
"""
import os
import re
import sys
from html.parser import HTMLParser

argv = sys.argv[1:]
text_file = None
if "--text" in argv:
    i = argv.index("--text")
    text_file = argv[i + 1] if i + 1 < len(argv) else None
    del argv[i:i + 2]
lang_arg = None
if "--lang" in argv:
    i = argv.index("--lang")
    lang_arg = argv[i + 1] if i + 1 < len(argv) else None
    del argv[i:i + 2]
technical = "--technical-reader" in argv
standalone = "--standalone" in argv
args = [a for a in argv if not a.startswith("--")]
if not args:
    print(__doc__)
    sys.exit(2)
path = args[0]
kind = {".docx": "docx", ".pptx": "pptx", ".md": "md", ".markdown": "md", ".txt": "txt"}.get(
    os.path.splitext(path)[1].lower(), "html")
src = open(path, encoding="utf-8", errors="ignore").read() if kind == "html" else ""
sibling = os.path.join(os.path.dirname(os.path.abspath(path)), "text.txt")
if kind == "html" and not text_file and os.path.exists(sibling):
    text_file = sibling
script_text = open(text_file, encoding="utf-8", errors="ignore").read() if text_file else ""

BLOCK_TAGS = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th", "figcaption", "caption",
              "summary", "dt", "dd", "blockquote", "button", "label", "div", "section", "article",
              "header", "footer", "aside", "span", "a", "strong", "em", "small", "text", "tspan", "title"}


class VisibleText(HTMLParser):
    """Collects blocks of visible text with the tag and class that contain them."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.skip = 0
        self.blocks = []  # (tag, classes, text)
        self.attr_texts = []  # aria-label, title, alt, tooltips
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "noscript", "template"):
            self.skip += 1
        for k in ("aria-label", "alt", "title", "data-tip", "data-tooltip"):
            if a.get(k):
                self.attr_texts.append(a[k])
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag not in ("br", "img", "meta", "link", "input", "hr", "source", "path", "rect", "circle", "line"):
            self.stack.append((tag, a.get("class", ""), []))

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "template"):
            self.skip = max(0, self.skip - 1)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                t, cls, buf = self.stack.pop(i)
                txt = re.sub(r"\s+", " ", "".join(buf)).strip()
                if txt:
                    self.blocks.append((t, cls, txt))
                    if self.stack:
                        self.stack[-1][2].append(" ")
                break

    def handle_data(self, data):
        if self.skip:
            return
        if self.stack:
            # text belongs to the innermost block; parents receive it when the child closes
            self.stack[-1][2].append(data)


def xml_text(fragment, tag):
    """Text of every <tag>...</tag> run in an Office XML fragment, joined."""
    import html as _h
    return _h.unescape("".join(re.findall(rf"<{tag}(?:\s[^>]*)?>([^<]*)</{tag}>", fragment)))


def extract_office():
    """Blocks of text from .docx/.pptx/.md/.txt, plus figure counts and per-section/slide figures."""
    import zipfile
    out_blocks, sections, slides = [], [], []
    if kind == "docx":
        z = zipfile.ZipFile(path)
        doc = z.read("word/document.xml").decode("utf-8", "ignore")
        current = None
        for para in re.findall(r"<w:p[ >].*?</w:p>", doc, re.S):
            style = re.search(r'<w:pStyle w:val="([^"]+)"', para)
            style = style.group(1).lower() if style else ""
            has_fig = bool(re.search(r"<pic:pic|<c:chart|<wp:inline|<wp:anchor|<v:shape", para))
            text = re.sub(r"\s+", " ", xml_text(para, "w:t")).strip()
            if text:
                if style.startswith(("heading", "title", "titolo")) or re.match(r"heading\d|titolo\d", style):
                    tag = "h1" if style in ("title", "heading1", "titolo1") else "h2"
                    current = [text, 0]
                    sections.append(current)
                elif "<w:numPr>" in para or style.startswith(("list", "elenco")):
                    tag = "li"
                else:
                    tag = "p"
                out_blocks.append((tag, "", text))
            if has_fig and current is not None:
                current[1] += 1
        figures = len(re.findall(r"<pic:pic|<c:chart", doc)) + len(re.findall(r"<w:tbl>", doc))
    elif kind == "pptx":
        z = zipfile.ZipFile(path)
        names = sorted((n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
                       key=lambda n: int(re.search(r"\d+", n.split("/")[-1]).group()))
        figures = 0
        for n in names:
            xml = z.read(n).decode("utf-8", "ignore")
            title = ""
            for sp in re.findall(r"<p:sp>.*?</p:sp>", xml, re.S):
                is_title = re.search(r'<p:ph[^>]*type="(?:title|ctrTitle)"', sp)
                for ap in re.findall(r"<a:p>.*?</a:p>|<a:p/>", sp, re.S):
                    t = re.sub(r"\s+", " ", xml_text(ap, "a:t")).strip()
                    if not t:
                        continue
                    if is_title:
                        title = (title + " " + t).strip()
                    else:
                        out_blocks.append(("li" if "<a:buChar" in ap or "<a:buAutoNum" in ap else "p", "", t))
            if title:
                out_blocks.append(("h2", "", title))
            figs = len(re.findall(r"<p:pic>|<c:chart|<a:tbl>|dgm|<p:cxnSp>", xml))
            figures += figs
            rel = n.replace("slides/", "slides/_rels/") + ".rels"
            notes = ""
            if rel in z.namelist():
                m = re.search(r'Target="\.\./notesSlides/(notesSlide\d+\.xml)"', z.read(rel).decode("utf-8", "ignore"))
                if m and "ppt/notesSlides/" + m.group(1) in z.namelist():
                    nx = z.read("ppt/notesSlides/" + m.group(1)).decode("utf-8", "ignore")
                    body = [sp for sp in re.findall(r"<p:sp>.*?</p:sp>", nx, re.S) if 'type="body"' in sp]
                    notes = re.sub(r"\s+", " ", " ".join(xml_text(b, "a:t") for b in body)).strip()
                    if notes:
                        out_blocks.append(("p", "notes", notes))
            slides.append((title or n.split("/")[-1], figs, notes))
    else:
        text = open(path, encoding="utf-8", errors="ignore").read()
        # fenced blocks come in pairs: a mermaid block is a figure, any other block is code, not prose
        text = re.sub(r"```mermaid[^\n]*\n.*?```", "[[figure: mermaid]]", text, flags=re.S)
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        figures = len(re.findall(r"!\[[^\]]*\]\(|\[\[figure: mermaid\]\]|<img\b", text))
        current = None
        for line in text.splitlines():
            l = line.strip()
            if not l:
                continue
            if l.startswith("#"):
                t = l.lstrip("#").strip()
                out_blocks.append(("h1" if l.startswith("# ") else "h2", "", t))
                current = [t, 0]
                sections.append(current)
            elif re.match(r"([-*+]|\d+[.)])\s", l):
                out_blocks.append(("li", "", re.sub(r"^([-*+]|\d+[.)])\s+", "", l)))
            elif not l.startswith("|"):
                out_blocks.append(("p", "", l))
            if re.search(r"!\[[^\]]*\]\(|\[\[figure: mermaid\]\]|<img\b|^\|", l) and current is not None:
                current[1] += 1
    return out_blocks, figures, sections, slides


class _NoHtml:
    links, attr_texts = [], []


if kind == "html":
    p = VisibleText()
    p.feed(src)
    raw_blocks = p.blocks
    office_figures, office_sections, office_slides = 0, [], []
else:
    p = _NoHtml()
    raw_blocks, office_figures, office_sections, office_slides = extract_office()
seen, blocks = set(), []
for t, cls, txt in raw_blocks:
    if t in BLOCK_TAGS and txt not in seen:
        seen.add(txt)
        blocks.append((t, cls, txt))
alltext = "\n".join(txt for _, _, txt in blocks) + "\n" + "\n".join(p.attr_texts) + "\n" + script_text
alltext = alltext.replace("\u2019", "'")  # typographic apostrophe, so «it’s» matches like «it's»
_low = " " + re.sub(r"\s+", " ", alltext.lower()) + " "
_it = sum(_low.count(w) for w in (" il ", " che ", " di ", " della ", " per ", " non ", " una ", " sono ", " è ", " gli ", " nel "))
_en = sum(_low.count(w) for w in (" the ", " and ", " of ", " to ", " is ", " for ", " that ", " with ", " are ", " this "))
lang = lang_arg or ("it" if _it > _en * 1.2 else "en" if _en > _it * 1.2 else "mixed")

out = {"BLOCK": [], "REVIEW": []}


def report(level, rule, examples, advice):
    examples = [e if len(e) < 140 else e[:137] + "..." for e in examples]
    out[level].append((rule, examples, advice))


def find(regex, text=alltext, flags=re.I, n=4):
    hits = []
    for m in re.finditer(regex, text, flags):
        a, b = max(0, m.start() - 50), min(len(text), m.end() + 50)
        hits.append(text[a:b].replace("\n", " / "))
    return hits[:n], len(hits)


# ---------- punctuation and symbols ----------
for ch, name in (("\u2014", "em dash"), ("\u2013", "en dash")):
    h, n = find(re.escape(ch), flags=0)
    if n:
        report("BLOCK", f"{name} ({ch}) x{n}", h,
               "Replace with a comma, colon, period or plain hyphen, and close the aside properly. "
               "Dashes used as a habit are one of the most recognizable signs of generated text.")
emoji = re.findall(r"[\U0001F300-\U0001FAFF☀-➿⭐⬆↔-⇿]", alltext)
if emoji:
    report("BLOCK", f"emoji or pictographs x{len(emoji)}", ["".join(sorted(set(emoji)))[:40]],
           "No emoji as icons or bullets: drawn SVG icons or words.")

# ---------- AI formulas (English and Italian) ----------
ai_rules = [
    # English
    (r"\b(?:isn'?t|aren'?t|(?:it'?s|this is|that'?s|is|are)\s+not)\s+(?:just\s+|only\s+|about\s+)?[^.;:\n]{1,60}[,;:]\s*(?:it'?s|it is|they'?re|they are|but|this is|that is)\b",
     "antithesis “it's not X, it's Y”", "Say what it is, with the reason. The antithesis is the most recognizable formula."),
    (r"\bnot\s+(?:just|only)\s+[^.\n]{1,70}\bbut\s+(?:also\s+)?", "“not only... but also”", "One sentence with both facts, or two sentences."),
    (r"\bmore than (?:just )?an?\s+\w+", "“more than just a...”", "Say the real thing without contrasting it with a straw man."),
    (r"\b(?:one|two|three|four|five|six|seven)\s+\w+[,.]\s+(?:one|a single)\s+\w+", "numeric slogan “three X, one Y”",
     "A claim title with a subject and a verb that states the conclusion."),
    (r"(?m),\s*(?:explained|illustrated|in brief|in short|in numbers|in practice|demystified|unpacked|decoded)\s*[.\n]?$",
     "title with a tail “X, explained”", "The title states the conclusion; the tail adds nothing."),
    (r"\b(?:here'?s (?:why|how|what|the thing)|here is (?:why|how|what)|the truth is|the point is|the thing is|spoiler|in a nutshell|tl;dr|the bottom line|"
     r"let'?s dive in|let'?s break (?:it|this) down|what if (?:i|we) told you|ever wondered)\b",
     "reveal formula", "Drop the announcement and write the information."),
    (r"\b(?:unlock\w*|unleash\w*|supercharg\w+|seamless(?:ly)?|elevat(?:es|ing)\b|elevate (?:your|the|our)|empower\w*|revolutioni[sz]\w+|game.?chang\w+|"
     r"cutting.?edge|next.?gen\w*|world.?class|best.?in.?class|all.?in.?one|effortless(?:ly)?|blazing(?:ly)? fast|"
     r"reimagin\w+|delve|tapestry|leverag\w+|synerg\w+|streamlin\w+|robust|holistic|take (?:your|it) to the next level|"
     r"say goodbye to|in today'?s (?:fast-paced )?world|end.to.end|tailored solutions?|360.degree view)\b",
     "brochure words", "Write the specific thing that happens, with the number or the example."),
    # Italian
    (r"\bnon (?:è|sono|era|serve|basta|si tratta di|parliamo di)\b[^.;:\n]{1,70}[,;:]\s*(?:è|sono|ma|bensì)\b",
     "antithesis “non è X, è Y”", "Say what it is, with the reason."),
    (r"\bnon (?:solo|soltanto)\b[^.\n]{1,80}\bma (?:anche)?\b", "“non solo... ma anche”", "One sentence with both facts, or two sentences."),
    (r"\b(?:più che|piuttosto che)\b[^.\n]{1,40},\s", "“più che X, Y”", "Say the real thing without contrasting it with a straw man."),
    (r"\b(?:due|tre|quattro|cinque|sei|sette)\s+\w+,\s+(?:un|una|uno|un')\s*\w+", "numeric slogan “tre X, un Y”",
     "A claim title with a subject and a verb that states the conclusion."),
    (r"(?m),\s*(?:illustrat[oaie]|spiegat[oaie]|in breve|in sintesi|in numeri|in pratica|nel dettaglio)\s*[.\n]?$",
     "title with a tail “X, illustrato”", "The title states the conclusion; the tail adds nothing."),
    (r"\b(?:ecco (?:perché|come|cosa)|la verità è|il punto è|in poche parole)\b|\bmorale:",
     "reveal formula (it)", "Drop the announcement and write the information."),
    (r"\b(?:sblocca\w*|potenzi(?:a|ano|are|ate|amo|ando)\b|rivoluzion\w+|senza soluzione di continuità|a portata di (?:click|clic|mano)|"
     r"il futuro (?:di|del|della)|in pochi (?:click|clic)|semplice e veloce|scopri come|esperienza senza pari|"
     r"a 360 gradi|valore aggiunto|soluzione su misura|cambia le regole)\b",
     "brochure words (it)", "Write the specific thing that happens, with the number or the example."),
]
for rx, name, advice in ai_rules:
    h, n = find(rx)
    if n:
        report("REVIEW", f"{name} x{n}", h, advice)

# Italian-specific tells (references/writing-it.md)
if lang in ("it", "mixed"):
    it_rules = [
        (r"\b(?:in un mondo in cui|nell'era (?:dell'|della |del |digitale)|oggi più che mai|viviamo in un'epoca|"
         r"scopriamo insieme|vediamo (?:insieme|nel dettaglio)|facciamo chiarezza|partiamo dalle basi|andiamo con ordine|"
         r"immergiamoci|tirando le somme|il futuro è già qui|le possibilità sono infinite|ottima domanda)\b"
         r"|(?:^|\n)\s*(?:in sintesi|in conclusione|per concludere|insomma)\b",
         "stock opening or closing (it)", "The first sentence says who, what and why now; the last one adds the decision "
         "or the next step. See writing-it.md, section 2."),
        (r"\b(?:è importante sottolineare|va detto che|vale la pena (?:notare|sottolineare|ricordare)|non è un caso che|"
         r"si fa presente che|si precisa che)\b", "empty emphasis (it)", "Write the fact directly."),
        (r"\bnon si tratta (?:solo |soltanto )?di\b[^.\n]{1,70}\bma di\b", "antithesis \u201cnon si tratta di X, ma di Y\u201d",
         "Say what it is, with the reason."),
        (r"\b(?:gioca(?:re|no)? un ruolo (?:chiave|fondamentale|cruciale|centrale)|fa(?:re|nno)? senso|"
         r"(?:abbiamo|ho|hanno) realizzato che|impatta(?:re|no|to)?\b|sfidant[ei]|focalizzar(?:e|si|ci)|performant[ei]|"
         r"(?:andiamo|andremo|vado|andrò) a (?:vedere|creare|analizzare|scoprire|definire|capire|implementare)|"
         r"in termini di|a livello di|nell'ottica di)", "calques from English (it)",
         "Use the Italian expression: \u00e8 decisivo, ha senso, ci siamo accorti, incide su, difficile, vediamo. "
         "See writing-it.md, section 3."),
        (r"\b(?:effettuazione|procedere all[a'e]|al fine di|in data odierna|qualora (?:dovesse|si dovesse)|"
         r"provvedere a|viene effettuat[oa]|vengono effettuat[ie])\b", "bureaucratic phrasing (it)",
         "An active verb with a subject: controlliamo, l'automazione invia la bozza, per, oggi, se succede."),
        (r"\b(?:chiavi in mano|all'avanguardia|rivoluzionari[oa]|esperienza unica|senza precedenti|sbloccare il potenziale|"
         r"ottimizzare i processi|massimizzare|sinergi[ae]|ecosistema|eccellenza|leader di settore|un vero e proprio|"
         r"il cuore (?:di|del|della|dello))\b", "brochure words (it, extra)",
         "Write the specific thing that happens, with the number or the example."),
        (r"(?<![\w'])E'(?=\s)|\b(?:perch\u00e8|poich\u00e8|affinch\u00e8|bench\u00e8|n\u00e8)\b|\betc\.", "typography (it)",
         "\u00c8 with the accent, perch\u00e9/poich\u00e9/n\u00e9 with the acute accent, ecc. instead of etc."),
    ]
    for rx, name, advice in it_rules:
        h, n = find(rx)
        if n:
            report("REVIEW", f"{name} x{n}", h, advice)

# three-fragment titles: “Fast. Clear. Yours.” or “Read, decide, act”
titles = [txt for t, _, txt in blocks if t in ("h1", "h2", "h3", "h4")]
if lang in ("it", "mixed"):
    small = {"di", "a", "da", "in", "con", "su", "per", "tra", "fra", "e", "o", "il", "lo", "la", "i", "gli", "le", "un",
             "una", "uno", "del", "della", "dei", "delle", "al", "alla", "nel", "nella", "che"}
    def _content(words):
        return [w for w in words if w.lower() not in small]
    tcase = [t for t in titles if len(_content(t.split())) >= 3 and not t.isupper()
             and sum(1 for w in _content(t.split()[1:]) if w[:1].isupper()) >= 0.75 * len(_content(t.split()[1:]))]
    if tcase:
        report("REVIEW", f"Title Case headings x{len(tcase)} (it)", tcase[:4],
               "Italian headings capitalize only the first word and proper names: Come funziona il sistema.")
tric = [t for t in titles if re.fullmatch(r"\W*(?:[^.,;!?]{1,22}[.,;]\s*){2}[^.,;!?]{1,22}[.!]?\W*", t)
        and len(t.split()) <= 9]
if tric:
    report("REVIEW", f"three-fragment titles x{len(tric)}", tric[:4],
           "The tricolon rhythm is a generated-text signature: one sentence that says the thing.")

# ---------- session jargon and process meta ----------
session = (r"\b(?:as (?:discussed|mentioned|agreed|decided|noted)(?: above| earlier| before)?|see above|"
           r"in (?:this|that|the previous) (?:session|chat|conversation)|we decided|"
           r"come (?:detto|visto|deciso|concordato|anticipato|discusso)(?: sopra| prima)?|vedi sopra|di cui sopra|"
           r"nella sessione|abbiamo deciso|"
           r"option [A-E]\b|opzione [A-E]\b|scenario [A-E]\b|decision D\d+|decisione D\d+|\bD\d{1,2}\b|\bv\d(?:\.\d)?\b|"
           r"harness|\bfix\b|TODO|TBD|to be (?:verified|confirmed)|da verificare|da confermare|draft for review|"
           r"bozza per validazione|internal (?:doc|document|note)|documento interno|pull request|\bPR #?\d+|"
           r"\bticket\b|\bF\d\b|\bC\d\b|\bT\d+\b|data (?:as of|read on)|last updated|dati letti il|aggiornato al)")
h, n = find(session, n=8)
if n:
    report("REVIEW", f"references to the working session or process x{n}", h,
           "The reader did not see the session: explain the concept in their words or drop the reference. "
           "Codes, versions, options and decision numbers do not belong on the page.")
if not technical:
    jargon = (r"\b(?:trigger|webhook|endpoint|payload|token|fallback|confidence|threshold|header|API|JSON|regex|cron|"
              r"prompt|LLM|embedding|pipeline|deploy|backend|frontend|query|workflow|gpt-[\w.-]+|parsing|retry|log)\b")
    h, n = find(jargon, n=8, flags=0)
    if n:
        report("REVIEW", f"technical terms x{n} (non-technical reader)", h,
               "For each term: does this reader need it? If so, explain it in one line at first use; otherwise "
               "describe what happens without the technical name. (Use --technical-reader to skip.)")

ids = [x for x in re.findall(r"(?<![\w/#.-])\d{7,}(?![\w-])", "\n".join(t for _, _, t in blocks))]
if ids:
    report("REVIEW", f"long numbers that look like IDs x{len(ids)}", ids[:5],
           "A bare ID says nothing: link to the object with a readable name.")

# ---------- structure ----------
eyebrow_cls = [] if kind != "html" else re.findall(r"class\s*=\s*[\"'][^\"']*\b(eyebrow|kicker|overline|pretitle|pre-title|supertitle|section-label|section-tag)\b", src, re.I)
if eyebrow_cls:
    report("BLOCK", f"eyebrows above titles x{len(eyebrow_cls)}", sorted(set(eyebrow_cls)),
           "Remove the small label above the title: a claim title is enough.")
num = [txt for t, _, txt in blocks if re.fullmatch(r"[(\[]?0\d[)\].]?|(?:Step|Phase|Part|Fase|Passo|Parte)\s*0?\d+", txt, re.I)]
if num:
    report("REVIEW", f"decorative numbering x{len(num)}", num[:6],
           "01/02/03 only when the order is information (a real process). Otherwise remove it.")
fillers = [t for t in titles if re.fullmatch(r"\W*(?:agenda|thank you|thanks|questions\??|q ?& ?a|summary|overview|"
                                                r"grazie|domande\??|sommario|indice)\W*", t, re.I)]
if fillers:
    report("REVIEW", f"filler sections or slides x{len(fillers)}", fillers[:6],
           "Every section or slide carries a claim. Drop agenda, thank-you and questions slides, or turn them into "
           "the decision or the next step.")
labels = [t for t in titles[1:] if len(t.split()) <= 3]
if len(titles) > 3 and len(labels) > len(titles) / 2:
    report("REVIEW", f"label titles {len(labels)}/{len(titles)}", labels[:6],
           "Strong titles are claims with a subject and a verb that state the section's conclusion "
           "(“The task closes as soon as the call ends”), not labels (“Overview”, “The process”).")
li = [txt for t, _, txt in blocks if t == "li"]
short = [x for x in li if len(x.split()) <= 4]
if len(li) >= 8 and len(short) / len(li) > 0.6:
    report("REVIEW", f"telegraphic lists ({len(short)}/{len(li)} items under 5 words)", short[:6],
           "Complete sentences with a subject and a verb: the reader starts from zero.")
paragraphs = [txt for t, _, txt in blocks if t in ("p", "figcaption", "dd")]
words = sum(len(x.split()) for x in paragraphs)
figures = len(re.findall(r"<svg\b|<canvas\b|<table\b|<img\b", src, re.I)) if kind == "html" else office_figures
if words < 250:
    report("REVIEW", f"little explanatory text ({words} words in paragraphs and captions)", [],
           "Show AND tell: every figure has a paragraph next to it saying what it shows and what it implies.")
if figures == 0:
    report("REVIEW", "no figures (charts, diagrams, tables, images)", [],
           "Every key concept should have a visual form.")
# figures per section: small SVGs (icons) do not count
body = re.sub(r"<script.*?</script>|<style.*?</style>", "", src, flags=re.S | re.I)
sections = re.split(r"<h2\b", body, flags=re.I)[1:]
if kind == "html" and sections:
    def large(m):
        vb = re.search(r'viewBox="\s*[\d.-]+\s+[\d.-]+\s+([\d.]+)\s+([\d.]+)', m)
        return not vb or float(vb.group(1)) * float(vb.group(2)) > 20000
    bare = []
    for s in sections:
        svgs = [m for m in re.findall(r"<svg\b[^>]*>", s, re.I) if large(m)]
        others = len(re.findall(r"<canvas\b|<table\b|<img\b|<figure\b|role=\"img\"|data-figure", s, re.I))
        if not svgs and not others:
            t = re.sub(r"<[^>]+>", "", s.split(">", 1)[-1].split("</h2", 1)[0]).strip()
            bare.append(t[:60])
    if len(bare) > len(sections) / 2:
        report("REVIEW", f"sections without a figure {len(bare)}/{len(sections)}", bare[:6],
               "Show AND tell: almost every section has its own visual form (diagram, chart, table, real example).")
if kind in ("docx", "md") and len(office_sections) >= 2:
    bare = [t[:60] for t, n in office_sections if n == 0]
    if len(bare) > len(office_sections) / 2:
        report("REVIEW", f"sections without a figure {len(bare)}/{len(office_sections)}", bare[:6],
               "Show AND tell: almost every section has its own figure (chart, diagram, table, the real thing) "
               "next to the paragraph that explains it.")
if kind == "pptx" and office_slides:
    bare = [t[:60] for t, n, _ in office_slides if n == 0]
    if len(bare) > len(office_slides) / 2:
        report("REVIEW", f"slides without a figure {len(bare)}/{len(office_slides)}", bare[:6],
               "One figure per slide, large: a native chart, a diagram drawn with shapes, the real thing.")
    no_notes = [t[:60] for t, _, nt in office_slides if len(nt.split()) < 8]
    if no_notes:
        report("REVIEW", f"slides without speaker notes {len(no_notes)}/{len(office_slides)}", no_notes[:6],
               "The full explanation, numbers and sources go in the speaker notes, written as what the presenter "
               "would say (references/formats.md, section 4).")
interactive = 0 if kind != "html" else len(re.findall(r"<button\b|<input\b|<select\b|<details\b|data-step|data-tour|data-view|data-beat|"
                             r"addEventListener\(\s*['\"](?:click|input|change|pointer)", src, re.I))
animated = 0 if kind != "html" else len(re.findall(r"@keyframes|<animate|requestAnimationFrame|IntersectionObserver|\.animate\(|gsap\.|new p5\(|"
                          r"getContext\(\s*['\"]webgl", src, re.I))
if kind == "html" and interactive == 0 and animated == 0:
    report("REVIEW", "no interactive or animated element", [],
           "Where it helps understanding: a guided tour of a diagram, today/proposed, “what if”, “?” on steps, "
           "details in <details>. See references/motion-and-interaction.md.")
# small tracked capitals (micro-labels): CSS rules with uppercase + letter-spacing
css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", src, re.S | re.I))
caps_rules = [sel.strip()[:40] for sel, rule in re.findall(r"([^{}]+)\{([^{}]*)\}", css)
              if "uppercase" in rule and "letter-spacing" in rule]
if len(caps_rules) >= 2:
    report("REVIEW", f"small tracked capitals in {len(caps_rules)} CSS rules", caps_rules[:5],
           "Scattered uppercase micro-labels read as generated: keep caps for dense table headers at most, "
           "otherwise use normal text.")
# a row of number tiles in the opening (hero-metric template): a hint only, class names vary
opening = body[: max(3000, len(body) // 5)]
tiles = re.findall(r'class\s*=\s*["\'][^"\']*\b(?:stat|stats|kpi|metric|metrics|tile|fact|facts|big-?num\w*|hero-num\w*)\b', opening, re.I)
numbers = re.findall(r">\s*(?:[≈~]?\s*\d[\d.,]*\s*(?:%|h|min|€|\$|k|x)?(?:\s*(?:→|->)\s*[≈~]?\s*\d[\d.,]*\s*(?:%|h|min|€|\$|k|x)?)?)\s*<", opening)
if len(tiles) >= 3 and len(numbers) >= 3:
    report("REVIEW", "row of big numbers in the opening", numbers[:4],
           "Allowed only when they are the point of the page, at most three, each with a sentence saying what is "
           "counted, the period and the base. Slogan numbers, intermediate figures or two-word labels: move them "
           "into sentences or into a chart that compares them.")

# ---------- platform rules (claude.ai artifact contract) ----------
platform = "REVIEW" if standalone else "BLOCK"
if kind == "html" and not re.search(r"<title>[^<]{2,}</title>", src[:8192], re.I):
    report("BLOCK", "no <title> in the first 8 KB", [], "A two-to-four-word name at the top of the file.")
if kind == "html" and not standalone and re.search(r"<!doctype|<html\b|<head\b|<body\b", src, re.I):
    report("BLOCK", "doctype/html/head/body tags in the file", [],
           "claude.ai adds the skeleton when publishing: write only the content (or use --standalone).")
if kind == "html" and "prefers-color-scheme" not in src and "color-scheme: dark" not in src.replace("color-scheme:dark", "color-scheme: dark"):
    report("REVIEW", "no dark theme", [], "Define light and dark tokens (or commit to one look on purpose and declare color-scheme).")
moves = re.search(r"@keyframes|transition\s*:|requestAnimationFrame|gsap\.|animate\(|IntersectionObserver", src)
if moves and "prefers-reduced-motion" not in src:
    report("BLOCK", "animation without prefers-reduced-motion", [], "Add the reduced-motion branch showing the finished state.")
if re.search(r"opacity\s*:\s*0\s*[;}]", src) and "prefers-reduced-motion" not in src:
    report("BLOCK", "elements at opacity:0 waiting for an animation", [],
           "The page must be complete at rest: animate from the visible state (recipe 5.1).")
for m in re.finditer(r"<script[^>]+src=[\"']([^\"']+)", src, re.I):
    u = m.group(1)
    if not re.match(r"https://(cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net/npm/|unpkg\.com|cdn\.tailwindcss\.com|code\.jquery\.com)", u):
        report(platform, "script from a host outside the artifact allowlist", [u], "Only cdnjs, jsdelivr/npm, unpkg, Tailwind play, jQuery.")
    elif re.search(r"@latest|@\d+(?:/|$)|/latest/", u) or not re.search(r"\d+\.\d+", u):
        report(platform, "library without an exact version", [u], "Pin the exact version (e.g. gsap/3.15.1).")
for m in re.finditer(r"""import\s[^'"]*from\s*['"](https?://[^'"]+)""", src):
    if not re.search(r"\d+\.\d+", m.group(1)):
        report(platform, "import without an exact version", [m.group(1)], "Pin the version in the URL or the import map.")
if re.search(r"<link[^>]+stylesheet[^>]+href=[\"'](?!https://fonts\.googleapis\.com)", src, re.I):
    report(platform, "external stylesheet not from Google Fonts", [], "Paste library CSS inline.")
for rx, name in ((r"\balert\(|\bconfirm\(|\bprompt\(", "alert/confirm/prompt (do nothing in an artifact)"),
                 (r"window\.print\(", "window.print (does nothing in an artifact)"),
                 (r"<iframe\b|<embed\b|<object\b", "iframe/embed/object (blocked in an artifact)"),
                 (r"<a[^>]+download\b", "download link (inert for viewers)")):
    if re.search(rx, src, re.I):
        report(platform, name, [], "See references/page-contract.md.")
if any(l.startswith(("mailto:", "tel:")) for l in p.links):
    report("REVIEW", "mailto:/tel: links", [], "Often do not work inside an artifact: also show the address as selectable text.")
if re.search(r"height\s*:\s*100vh", src):
    report("REVIEW", "height 100vh", [], "An opening one screen tall pushes everything else out of the first frame.")
if "viewport-fit-sides" in src and not re.search(r"max\(\s*16px\s*,\s*env\(safe-area-inset-left", src):
    report("BLOCK", "viewport-fit-sides meta without the max(16px, env(...)) gutter", [], "The meta goes only together with both side paddings.")

# ---------- output ----------
print(f"check.py  {path}")
print(f"text ({kind}, language {lang}): {words} words in paragraphs/captions/notes, {len(titles)} titles, {figures} figures, "
      + (f"{interactive} interactive controls, {animated} animation signs, {len(p.links)} links" if kind == "html"
         else f"{len(office_slides)} slides" if kind == "pptx" else f"{len(office_sections)} sections")
      + ("" if kind != "html" else f"; also read {os.path.basename(text_file)}" if text_file
         else "; script-written text not read (no text.txt)"))
for level in ("BLOCK", "REVIEW"):
    for rule, examples, advice in out[level]:
        print(f"\n[{level}] {rule}\n  -> {advice}")
        for e in examples:
            print(f"     · {e}")
if not out["BLOCK"] and not out["REVIEW"]:
    print("\nNothing to report.")
print(f"\n{len(out['BLOCK'])} to fix, {len(out['REVIEW'])} to reread by hand.")
sys.exit(1 if out["BLOCK"] else 0)
