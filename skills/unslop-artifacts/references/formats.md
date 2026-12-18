# Formats

The principles of the skill do not change with the medium: a reader card, a fact inventory, an argument made of claim titles, one figure per section with its explanation, nothing from the working session. What changes is how each part is built, how interaction is replaced where the medium is static, and how you check the result.

## Contents

1. Choosing the medium
2. HTML pages and artifacts
3. Documents and reports
4. Slide decks
5. Infographics and carousels
6. Chat previews and canvases
7. Checking documents, decks and images
8. Markdown destinations

## 1. Choosing the medium

Use the medium the user asked for. When they did not say, pick it from how the output will be used, and say in one line why you picked it.

| The output will be... | Medium | Why |
|---|---|---|
| Shared by link, read on a phone, explored | HTML page or artifact | Interaction (tours, toggles, simulators) and the richest show-and-tell |
| Edited, commented, signed, printed or attached to an email | Document (Word, Google Docs, PDF) | People change it as text; layout must survive their edits |
| Projected in a meeting or presented live | Slide deck (PowerPoint, Google Slides, Keynote, or an HTML page with "Present" mode) | One idea at a time, speaker notes carry the full explanation |
| Posted on social media, printed as a poster, dropped in a chat | Infographic or carousel (PNG, PDF) | It must travel as one image or a short sequence |
| Worked on inside a chat assistant | That assistant's preview, page or canvas | The user iterates on it in place |

When the same content goes into more than one medium (a deck for the call and a report to send afterwards), write the reader card, the facts and the argument once, then rebuild the layout for each medium. A deck exported as a report, or a web page pasted into slides, reads badly in both.

## 2. HTML pages and artifacts

This is the medium the rest of the references describe in detail: `page-contract.md` for the platform rules of a claude.ai artifact, `visual-forms.md`, `motion-and-interaction.md`, `presentations.md` and `patterns.md`. A self-contained HTML file works the same way outside claude.ai (open it locally, attach it, host it); the CDN and frame limits then become recommendations, and `scripts/check.py --standalone` checks it accordingly.

## 3. Documents and reports

Word files, Google Docs, PDF reports, documents in a docs tool. People read them on a laptop or on paper, comment on them and change them.

**Structure**
- Title, then a short opening: two to four sentences with who, what, why now, on which data and what follows. A one-page summary at the top only when the document is longer than five or six pages, written as claims, not as a list of headings.
- Headings are claim titles, styled with the document's real heading styles (Heading 1, Heading 2), so the navigation pane and the table of contents work.
- One figure per section, placed next to the paragraph that explains it, with a numbered caption that says what to look at ("Figure 2. Drafts sent as is across the 40 test emails, October"). Keep figure and paragraph on the same page when you can.
- Detail on demand becomes an appendix, a clearly titled subsection, or a link to the source. Long lists go in a table in the appendix.

**Figures**
- Charts: native and editable when the user or the client will change the numbers (a chart object in Google Docs, a chart created in a template and updated with new data in Word). Otherwise a chart image at twice its display size, or SVG where the editor supports it, with the data table in the appendix.
- Diagrams and flowcharts: drawn with the document's shapes when the reader will edit them; otherwise built as SVG or HTML in the output's style and inserted as an image (follow `visual-forms.md`: main path highlighted, arrows with a verb, the human step emphasized).
- The real thing: the email, the quote, the message, as a cropped image or a small table that reproduces it, marked as an example when the data is invented.

**What replaces interaction**
| In an HTML page | In a document |
|---|---|
| Guided tour of a process | A numbered strip: the diagram repeated small, one step highlighted in each, with one sentence under each |
| Today / proposed toggle | Two figures side by side, the same diagram with only the changed parts different |
| "What if" slider | A table of three scenarios (low, expected, high) with the consequence written in a sentence for each |
| "?" on a step | A footnote or a short "why" sentence right under the figure |
| Collapsible details | An appendix with a pointer in the text |

**Brand**: the template's styles (fonts, heading colors, table style), the logo in the header only if the brand asks for it. Do not paint each heading by hand: change the style.

**Tools**: the `docx` skill if your environment has one; python-docx or the `docx` npm package for Word files; pandoc from Markdown with a reference document that carries the styles (`pandoc in.md -o out.docx --reference-doc=template.docx`); the Google Docs API or the user's own connector for Google Docs. Check with section 7.

## 4. Slide decks

PowerPoint, Google Slides, Keynote, or an HTML page with the "Present" mode of `presentations.md`. A deck is read twice: projected while someone talks, then alone by whoever receives the file. Write for both.

**Structure**
- One idea per slide. The slide title is the claim, a full sentence of at most two lines ("Tom's inbox time drops from two hours to under one").
- One figure per slide, large. A short complete sentence on the slide when the figure needs it; the full explanation, the numbers and their sources in the **speaker notes**, written as what the presenter would say plus the answers to the two most likely objections.
- An opening slide that states the thesis and the context; a closing slide with the decision or the next step, not "Thank you" or "Questions?". No agenda slide unless the deck is long enough to need one; if it does, the agenda is made of the claims.
- A deck that will travel without its presenter gets a reading version: the same argument as a document or an HTML page, or slides with fuller on-slide text. Say which one you made.

**Figures**
- Charts: native chart objects (python-pptx and pptxgenjs both create them), so the client can edit the data. Direct labels, no 3D, no legend when the series can be labeled.
- Diagrams: drawn with the deck's shapes and connectors, aligned to a grid, so they can be edited and they scale cleanly. An image only for what cannot be drawn (a screenshot, a photo).
- The real thing: a screenshot or a rebuilt mock of the email, the quote, the screen, large enough to read from the back of the room.

**What replaces interaction**
- A sequence: a build, either the same slide repeated with one more step highlighted each time (robust in every viewer and in PDF exports), or appear animations on click (python-pptx has no animation API, so they need XML edits; keep them rare).
- Today / proposed: two consecutive slides with the same diagram, only the changed parts different, so the change jumps out when the slide advances.
- "What if": three scenarios on one slide, or a short series of slides with the same chart and different inputs.

**Brand**: start from the client's template or master when it exists, and keep its layouts. Otherwise set the theme colors and fonts once in the master. 16:9 unless the user asks otherwise. Body text no smaller than 18 pt when projected; check that no text box overflows.

**Avoid**: bullet walls, a bullet that is a fragment, decorative stock icons on every slide, title-only slides with a big number and no base, a different layout on every slide for variety's sake.

**Tools**: the `pptx` skill if your environment has one; python-pptx (shapes, connectors, native charts, speaker notes via `slide.notes_slide.notes_text_frame`); pptxgenjs in JavaScript; the Google Slides API or the user's connector; a ready-made slides type of the platform when there is one. If the user edits decks by hand, export their latest version and work from it instead of regenerating from scratch. Check with section 7.

## 5. Infographics and carousels

A single image (a poster, a one-page summary, a social post) or a short sequence of frames (a carousel). It travels without you, often on a phone, often seen for a few seconds.

**Structure**
- One message per image, stated as the title: a claim, not a topic.
- A reading path the eye can follow (top to bottom, or a clear Z), three to five blocks at most per frame.
- Every number with its period and base on the image itself; a source line at the bottom.
- Text on the image is short but complete: sentences, not fragments. The full explanation lives in the caption or the post text, and in the alt text, which describes what the image says, not what it looks like.
- Carousel: frame one states the conclusion, each frame carries one claim with its figure, the last frame says what to do or where to read more. Frames share the same grid so the swipe feels continuous.

**Sizes**: 1080 x 1350 (portrait post), 1080 x 1920 (story, reel cover), 1080 x 1080 (square), 1200 x 627 (link preview), A4 or Letter for print. Text no smaller than about 28 px on a 1080 px wide image, so it reads on a phone.

**Building**: lay it out in HTML and CSS (or SVG) at the exact pixel size, with the brand tokens, then render it to PNG at twice the size with a headless browser, for example:

```bash
chrome --headless --hide-scrollbars --force-device-scale-factor=2 --window-size=1080,1350 --screenshot=frame-1.png frame-1.html
```

Use the same file with different content for each frame of a carousel. For print, render to PDF instead.

**Before generating images with an image model**, agree on the concept and the copy with the user: the text and the claim are the hard part, and an image model will not get the numbers right.

## 6. Chat previews and canvases

Chat assistants now render rich output inside the conversation. What they offer changes often, so check the host's current documentation; this is the situation verified on 2026-12-18.

- **ChatGPT.** The old canvas was replaced on 2026-05-28 by writing blocks and code blocks inside the answer.
  - *Code blocks with Preview* render HTML pages, React components, SVG, Mermaid diagrams and Vega or Vega-Lite charts in a sandbox. Outside resources (a CDN library, a web font) may need the user's permission before they load, and workspace admins can turn network access off. Build the page as in section 2, in one file, with the fewest outside resources possible, and prefer SVG or Vega-Lite for charts because they render without permission prompts.
  - *Writing blocks* hold formatted text (headings, lists, links): treat them as a document (section 3), with the static equivalents of interaction.
  - *Pages* (in a Space) accept charts and interactive content; *Slides* (in a Space) export to PowerPoint, PDF and Google Slides, so follow section 4; *Sites* publish a light page or report at a URL, so follow section 2.
  - Scripts bundled with a skill do not run in standard Chat; they do run in Work and in Codex.
- **Other assistants with a canvas or preview panel** (Gemini, Claude): use the medium the panel holds. A document panel follows section 3; a panel that previews code follows section 2, within its own limits on libraries and network.

When the user will move the work out of the chat (export to a document, paste into a deck, publish), build it for the destination from the start.

## 7. Checking documents, decks and images

1. **Text**: `python3 -I scripts/check.py file.docx` (also `.pptx`, `.md`, `.txt`). It extracts the text and checks AI formulas, session jargon, dashes, label titles and fragment-only lists; for decks it also counts slides without any figure and slides without speaker notes.
2. **Look**: render to PDF and then to images, and look at the first page or slide and two or three others:
   ```bash
   soffice --headless --convert-to pdf --outdir out/ file.pptx      # LibreOffice; also .docx, .odp, .odt
   pdftoppm -png -r 80 out/file.pdf out/page                         # poppler-utils: one PNG per page
   ```
   Look for text that overflows its box, figures far from their paragraph, fonts that fell back to a default, unreadable small text.
3. **Infographics**: open the PNG at the size it will be seen (a phone screen), and check contrast and the smallest text.
4. One round of fixes, then deliver, as in the main procedure.

## 8. Markdown destinations

READMEs, wikis, Notion pages, long chat messages and emails. The writing rules apply in full. For figures: Mermaid where the destination renders it (GitHub, many wikis), images otherwise, tables for comparisons, and links to every object mentioned. Keep claim titles as headings. In email and chat, the opening sentence carries the conclusion; the figure, if any, is an attached image or a link to the page.
