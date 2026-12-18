# Patterns from strong show-and-tell pages

What the best show-and-tell pages have in common, worked writing examples, the rules that follow from them, and reusable components with their code. Reuse the solutions, not the look: each page takes its direction from the brand or from its subject (`references/brand-and-direction.md`).

The examples use three invented cases, so they can be read and copied without any client data:

- **Harbor Travel**, a travel agency with six people. Sara owns it; Tom answers the shared inbox. An automation writes reply drafts in Gmail. It was tested on 40 emails from October: 34 drafts could be sent as is, Tom rewrote 4, and 2 emails were sorted into the wrong kind of request.
- **Oakline Windows**, a window maker. An AI agent drafts quotes. Today a quote takes 3 h 10 min by hand; with the agent it takes about 25 min of review. Oakline sends about 40 quotes a month, and the share of quotes with an error drops from 6% to about 1%.
- **An SEO analysis tool**, a SaaS product reviewed stage by stage (site reading, search results analysis, moves, report), with a verdict for each stage.

## Contents

1. The page recipe
2. Writing examples
3. Rules drawn from strong pages
4. Reusable components

## 1. The page recipe

The strongest pages follow, with variations, the same sequence:

1. **An opening that stands on its own.** The thesis (in the h1 or the first sentence), a lede that says what was done, on which data and what the page contains, up to three numbers each with its base, and a line with the date and who the page is for. Beside it, a figure, or one big number with its sentence.
2. **Method before results when the reader has to trust the findings.** For example a short "What I did not look at" section, a step-by-step account of the test run, or a legend of evidence types.
3. **Sections built on one template:** a heading, a sentence that gives the result with its number or says how to read the figure, the figure, a caption with the base or the consequence, and the table of numbers in `details`.
4. **Before and after, or today and proposed,** side by side in the same visual language.
5. **A verdict for each part,** in a fixed layout, when the page assesses a system.
6. **A close with the decisions:** the proposal and the alternative, who decides, and answers already given, with their date.
7. **Sources and method** at the bottom, with each type of evidence kept distinct.

Headings vary across strong pages. Some state the claim outright ("A quote takes 3 hours and 10 minutes today"). Some ask the question the figure answers ("What does the analysis actually see of the search results?") and give the answer in the sentence below. Some use a short label and move the claim down into the subheads or the bold caption. What they all share is a complete claim, with a number or a fact, in the first sentence after the heading. Prefer the first two styles; a label heading works only when the claim follows at once.

### Big numbers in the opening

Big numbers in the opening are allowed only when they are the point of the page. Use three at most, and put a sentence next to each one that says what is counted, over what period and on what base: "34 of the 40 emails that reached Harbor Travel's shared inbox in October got a draft Tom could send as is." A tile with a slogan number ("Always", "100%") or an intermediate figure is the template to avoid. When the numbers are not the point, leave them out of the opening and put them in the section where they matter.

The snippets in section 4 are distilled from pages that worked and then cleaned up: generic names, the invented cases above, and sentence-case labels where the original used uppercase monospace.

## 2. Writing examples

### Good sentences and headings (they explain, with a subject and context)

1. "It reads the site like a consultant. It judges the search results on too little data." (Main heading of the SEO tool review: one strength and one limit, both concrete.)
2. "The red circle with the exclamation mark marks the most important cell: the prompt asks for a judgment that needs this data, but the data never arrives. That is where the model makes things up." (SEO tool review: says how to read the figure and why it matters.)
3. "Each row is a Google result for one keyword. The analysis reads the first five in full, sees only the title and address of results 6 to 10, and sees nothing past the tenth." (SEO tool review, caption of the opening figure.)
4. "Most drafts go out without changes", followed by "That is why the drafts can go straight to Tom instead of waiting for Sara's review. Of the 40 emails that reached the shared inbox in October, 34 got a draft Tom sent as is." (Harbor Travel: the fact as the heading, then why it matters, then the number.)
5. "Letting the automation send replies on its own would free Tom entirely, but 2 of the 40 test emails were sorted into the wrong kind of request, and those customers would have received an answer to a question they never asked." (Harbor Travel: the rejected alternative, with its cost.)
6. "Requests that arrive by phone or WhatsApp never reach the shared inbox, so no automation will see them: what fixes that is a team habit, such as forwarding them to the inbox." (Harbor Travel: separates what the automation solves from what stays a process question.)
7. "A quote takes 3 hours and 10 minutes today" (Oakline Windows, section heading: the measure is in the heading.)
8. "Our cost only sets the lowest price we can charge. The highest is set by the customer's alternative: a consultant, an agency or another tool." (SEO tool pricing: an argument in two short sentences.)
9. "Customers have to learn six different limits, and the code keeps six separate counters." (SEO tool pricing: today's problem seen by the customer and by the developer.)
10. "The report gets cut off on a phone" and, in the proposal, "One line of CSS: min-width: 0 on the row of the report's table of contents." (SEO tool flows: the problem as the customer sees it, then the fix with its cost.)
11. "After the first report the app is mature. (...) From there it needs small fixes, not a redesign." (SEO tool flows: also says what to leave alone.)
12. "Today 6% of quotes have an error: at about 40 quotes a month, that is two or three customers a month who receive a wrong price." (Oakline Windows: the percentage turned into something the reader can count.)
13. "The share of drafts Tom can send as is will stay near 34 in 40: the other six were unusual requests, like a group booking or a complaint, and the past replies the automation learns from contain almost none of those." (Harbor Travel: the figure and its explanation in the same sentence.)
14. "The search result card stays a Google result: blue titles, gray addresses and text, in every palette." (SEO tool brand exploration: the rule, with the reason left implicit, which is that readers must recognize Google.)
15. "Orange and coral: those are the colors of the two best-known competitors." (SEO tool brand exploration: a rejected option with its reason, in one line.)

### Sentences that break the rules, with a rewrite

1. **Telegraphic.** "Solid measurement; actions out of MVP scope." (One-line verdict on the AI visibility stage of the SEO tool.)
   Rewrite: "It measures well whether AI answers cite the site, but the result never becomes a move in the plan: that was a choice, postponed until after the first version."
2. **Telegraphic.** "Zero wait, small effort. Covers much of the criticism." (Label on the "Now" lane of a priority chart.)
   Rewrite: "These fixes don't make the analysis any slower and take little work; on their own they solve a good share of the problems described above."
3. **Telegraphic, two judgments with no content.** "Excellent engineering, two SEO risks." (Verdict on the moves stage.)
   Rewrite: "The code that decides whether to create a page or improve an existing one is well built. There are two risks: it does not flag when two pages compete for the same search, and it creates template variants just because they have search volume, which Google may treat as doorway pages."
4. **Internal code left unexplained.** "Status: P3 is built, not yet measured."
   Rewrite: "Status: [the phase, named in full] (P3 in the plan) is built, but it has not yet been measured on the recorded analyses."
5. **Developer jargon.** "SEO judgment on the smallest model. Low effort, 3 turns, 1 cent per agent."
   Rewrite: "Today the hardest SEO decisions are made by the cheapest model, with brief reasoning (3 steps, 1 cent per decision)."
6. **Abbreviation in a label.** Chips reading "S-M effort" and "v1 + v2" on a priority chart.
   Rewrite: "small or medium effort", "helps both engines".
7. **Eyebrow pointing back to an index.** "Problems 2 and 4 · root cause" above the heading "What each agent sees when it decides".
   Rewrite: no eyebrow. The h2 becomes "The agents judge data they never receive", and the cross-reference moves into the first sentence: "This is the root of two of the six problems: authority is ignored and the value estimates are fragile."
8. **Heading built on a formula of three.** "The harness: what it fixes, what it inherits, how it is measured"
   Rewrite: "The new decision engine decides better, but works on the same fragile data"
9. **Codes in a row with no names.** "Flow: customer questions · proposals F5 F2 G1"
   Rewrite: "The proposals that fix it: ask the questions one at a time while the site is being read (F5), ...", with the full name first and the code in parentheses.
10. **Code in a heading.** "Guides included (Q4)"
    Rewrite: "How many step-by-step guides the plan includes"
11. **Label heading.** "Small formats"
    Rewrite: "In small formats the symbol stays one color", taken from the sentence below it: "In the browser tab and the favicon the symbol is one color; in the app icon and the avatar it keeps both colors."
12. **Label used as a fragment inside a paragraph.** "What happens today. Eight empty fields all at once, after the site-reading wait, written like notes..."
    Rewrite: "Today the eight questions arrive all at once, as empty fields, after the wait for the site reading."
13. **A long dash standing in for an empty cell.** Long dashes in the empty cells of the table of test emails.
    Rewrite: leave the cell empty with `aria-label="none"`, or write the word "none".

## 3. Rules drawn from strong pages

- The first sentence after every heading is a complete claim, with a subject, a verb and a number or a fact. The heading itself can be the claim or the question the figure answers; avoid a bare label ("Small formats", "In short").
- Every figure has a descriptive title that includes the base ("40 emails from the shared inbox, October"), a sentence on how to read it when that is not obvious, a caption with the consequence in bold, and the numbers in a `details` block.
- Every tooltip also opens from the keyboard. Each "?" explains why, with a data point.
- Before and after use the same visual language. A verdict for each part uses a fixed layout.
- Decisions close the page: the proposal, the alternative, who decides, and answers already given, with their date.
- The method also states what was not looked at.
- No eyebrows and no uppercase monospace labels (use sentence case and bold), no 01/02 numbering, and no em or en dashes, not even in empty table cells: leave them empty or write "none".
- Internal codes (P3, Q4 and the like) always come with their full name at first use, and never stand alone in a heading.
- No third parties' personal data on the page: roles instead of names, no addresses, no links to records of individual people.
- Animations start from the final state, already drawn; they replay with a button, pause off screen and respect `prefers-reduced-motion`.
- Few containers: a box only where it really groups something (a figure, a card, a decision). A long page that reads well can get by with a couple dozen boxes; one with well over a hundred reads in fragments.

## 4. Reusable components

Cleaned up from working pages: generic names, the invented cases above, sentence-case labels. The CSS variables (`--ink`, `--panel`, `--rule` and so on) are those of the skeleton in 4.13; rename them to your page's tokens.

### 4.1. Hero: thesis, lede, three numbers with their base, a figure

The second half of the thesis can go in a quieter color (`.dim`) when the thesis has two parts. The figure on the right here is a unit chart, one square per test email. If you use one big number there instead, drop the facts row or cut it to two numbers, so the opening never shows more than three. The `--hero-*` tokens are the opening's own colors (often a dark band); define them in `:root` next to the skeleton's tokens.

```html
<header class="hero" id="thesis">
  <div class="wrap hero-grid">
    <div>
      <h1>Most replies can go out as drafted. <span class="dim">The unusual requests still need Tom.</span></h1>
      <p class="lede">We ran the draft automation on the 40 emails that reached Harbor Travel's shared inbox in October and compared each draft with the reply Tom actually sent. The page walks through the six emails that needed him and what we would change.</p>
      <dl class="facts">
        <div><dt>34</dt><dd>of the 40 October emails got a draft Tom could send as is</dd></div>
        <div><dt>4</dt><dd>drafts Tom rewrote before sending, out of the same 40</dd></div>
        <div><dt>2</dt><dd>emails sorted into the wrong kind of request, out of the same 40</dd></div>
      </dl>
      <p class="meta">Prepared on November 4, 2026 for Sara and Tom at Harbor Travel</p>
    </div>
    <figure class="hero-fig">
      <div class="units" role="img" aria-label="40 squares, one per test email: 34 sent as is, 4 rewritten by Tom, 2 sorted into the wrong kind of request"></div>
      <figcaption>One square per email in the October test. Solid: sent as is. Striped: rewritten by Tom. Outlined: wrong kind of request.</figcaption>
    </figure>
  </div>
</header>
```
```js
document.querySelector('.units').innerHTML =
  [['sent', 34], ['rewritten', 4], ['wrong', 2]].map(([kind, n]) => `<i class="u ${kind}"></i>`.repeat(n)).join('');
```
```css
.hero{background:var(--hero-bg);color:var(--hero-ink);padding:clamp(40px,7vw,88px) 0}
.hero-grid{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:end}
.hero h1{font:800 clamp(34px,5.2vw,60px)/1.04 var(--font-display);letter-spacing:-.02em;max-width:20ch}
.hero h1 .dim{color:var(--hero-ink-2)}
.lede{font-size:clamp(17px,1.6vw,20px);max-width:60ch;margin-top:18px;color:var(--hero-ink-2)}
.facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin:28px 0 0;border-top:1px solid var(--hero-rule)}
.facts>div{padding:14px 14px 0 0}
.facts>div+div{padding-left:14px;border-left:1px solid var(--hero-rule)}
.facts dt{font:800 clamp(28px,3.4vw,40px)/1 var(--font-display)}
.facts dd{margin:8px 0 0;font-size:13.5px;line-height:1.4;color:var(--hero-ink-2)}
.units{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:4px;max-width:280px}
.u{aspect-ratio:1;border-radius:2px;background:var(--hero-ink)}
.u.rewritten{background:repeating-linear-gradient(45deg,var(--hero-ink) 0 2px,transparent 2px 5px)}
.u.wrong{background:none;box-shadow:inset 0 0 0 1.5px var(--hero-ink)}
.hero-fig figcaption{margin-top:12px;font-size:13.5px;color:var(--hero-ink-2)}
@media (max-width:760px){.hero-grid,.facts{grid-template-columns:minmax(0,1fr)}.facts>div+div{border-left:0;padding-left:0}}
```

### 4.2. Section template: heading, result sentence, figure, caption, numbers in `details`

The sentence under the heading carries the number; the figure has a descriptive title with its base; the caption puts the key sentence in bold and links to the source; a "Show the numbers" toggle holds the table.

```html
<section class="s" id="drafts">
  <h2>Most drafts go out without changes</h2>
  <p class="s-intro">That is why the drafts can go straight to Tom instead of waiting for Sara's review. Of the 40 emails that reached the shared inbox in October, 34 got a draft Tom sent as is.</p>
  <figure class="fig">
    <span class="fig-title">What happened to each draft, 40 emails from the shared inbox in October</span>
    <div class="chart" id="c-drafts"></div>
    <figcaption><b>34 of 40 drafts went out unchanged.</b> Tom rewrote 4, and 2 answered the wrong kind of request. <a href="#">Test sheet</a></figcaption>
    <details class="numbers">
      <summary>Show the numbers</summary>
      <div class="tbl"><table>
        <thead><tr><th>Outcome</th><th class="r">Emails</th><th class="r">%</th></tr></thead>
        <tbody>
          <tr><td>sent as is</td><td class="r">34</td><td class="r">85</td></tr>
          <tr><td>rewritten by Tom</td><td class="r">4</td><td class="r">10</td></tr>
          <tr><td>wrong kind of request</td><td class="r">2</td><td class="r">5</td></tr>
        </tbody>
      </table></div>
    </details>
  </figure>
</section>
```
```css
.s{margin-top:clamp(56px,8vw,96px)}
.s h2{font:800 clamp(26px,3.4vw,40px)/1.1 var(--font-display);max-width:24ch}
.s-intro{margin-top:14px;max-width:64ch;font-size:17px;color:var(--ink-2)}
.fig{margin-top:24px;background:var(--panel);border:1px solid var(--rule);border-radius:14px;padding:clamp(14px,2.4vw,26px);min-width:0}
.fig-title{display:block;font:700 16px var(--font-display)}
.fig figcaption{margin-top:12px;font-size:14px;color:var(--muted);max-width:72ch}
.fig figcaption b{color:var(--ink);font-weight:600}
.numbers{margin-top:14px}
.numbers summary{cursor:pointer;font-weight:600;color:var(--ink-2)}
.tbl{overflow-x:auto}
.r{text-align:right;font-variant-numeric:tabular-nums}
```

### 4.3. Verdict card for each part, with a state you can read from its shape

The state has a shape as well as a color; the side bar takes the state color from a single variable; the evidence is labeled by type. In the list of stages, put a one-sentence verdict next to each name.

```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-good" viewBox="0 0 16 16"><circle cx="8" cy="8" r="8" fill="var(--good)"/></symbol>
  <symbol id="i-warn" viewBox="0 0 16 16"><path d="M8 .8 15.4 14.6H.6Z" fill="var(--warn)"/></symbol>
  <symbol id="i-crit" viewBox="0 0 16 16"><rect x=".5" y=".5" width="15" height="15" rx="3.5" fill="var(--crit)"/></symbol>
  <symbol id="i-absent" viewBox="0 0 16 16"><circle cx="8" cy="8" r="6.8" fill="none" stroke="var(--absent)" stroke-width="1.8" stroke-dasharray="2.6 2.2"/></symbol>
</svg>

<article class="card warn" id="st-serp">
  <h3>Search results analysis</h3>
  <p class="st"><svg aria-hidden="true"><use href="#i-warn"/></svg>Needs fixing: it decides the intent on too little data</p>
  <dl>
    <dt>What it does</dt><dd>For each keyword it receives the first 5 results and the features of the results page, and returns the intent, the page type and the opportunity.</dd>
    <dt>Verdict</dt><dd>The approach is right, but <b>the intent is decided on 5 results</b>, from desktop only.</dd>
    <dt>What I would change</dt><dd><ul><li>Use the page types of the top 10, which are already stored.</li></ul></dd>
  </dl>
  <p class="ev"><span class="badge code">serp_stage.py</span><span class="badge kb">course, lesson and date</span></p>
</article>
```
```css
.card{position:relative;background:var(--panel);border:1px solid var(--rule);border-radius:12px;padding:20px;scroll-margin-top:80px;transition:box-shadow .3s,border-color .3s}
.card::before{content:"";position:absolute;left:-1px;top:18px;bottom:18px;width:3px;border-radius:0 3px 3px 0;background:var(--st)}
.card.good{--st:var(--good)} .card.warn{--st:var(--warn)} .card.crit{--st:var(--crit)}
.card.flash{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.st{display:inline-flex;align-items:center;gap:6px;margin-top:6px;font-size:13.5px;font-weight:600}
.st svg{width:16px;height:16px;flex:none}
.card dl{display:grid;gap:10px;margin:14px 0 0}
.card dt{font-size:13px;font-weight:700;color:var(--muted)}  /* sentence case and bold, not uppercase monospace */
.card dd{margin:2px 0 0;line-height:1.55;color:var(--ink-2)}
.badge{display:inline-block;margin:8px 6px 0 0;padding:2px 8px;border:1px solid var(--rule-strong);border-radius:4px;font-size:12px;color:var(--ink-2)}
.badge.inf{border-style:dashed} .badge.kb{border-color:var(--accent);color:var(--accent)}
```

### 4.4. Shared tooltip: mouse, keyboard and multi-line text

Delegation on `[data-tip]`, positioning that stays inside the viewport, keyboard focus, and lines split on "|". Put a single `<div id="tip" hidden></div>` at the end of the body. The content comes from the page author; if it were free text, use `textContent`.

```html
<div id="tip" hidden></div>   <!-- once, at the end of the body -->
```
```js
const tip = document.getElementById('tip');
function place(x, y) {
  const w = tip.offsetWidth, h = tip.offsetHeight;
  let l = x + 14, t = y + 14;
  if (l + w > innerWidth - 8) l = x - w - 14;
  if (t + h > innerHeight - 8) t = y - h - 14;
  tip.style.left = Math.max(8, l) + 'px'; tip.style.top = Math.max(8, t) + 'px';
}
function show(el, x, y) {
  const t = el.dataset.tip; if (!t) return;
  tip.innerHTML = t.split('|').map(s => `<div>${s}</div>`).join('');
  tip.hidden = false; place(x, y);
}
const target = e => e.target.closest && e.target.closest('[data-tip]');
document.addEventListener('pointerover', e => { const el = target(e); if (el) show(el, e.clientX, e.clientY); });
document.addEventListener('pointermove', e => { if (!tip.hidden) place(e.clientX, e.clientY); });
document.addEventListener('pointerout', e => { if (target(e)) tip.hidden = true; });
document.addEventListener('focusin', e => { const el = target(e); if (!el) return; const r = el.getBoundingClientRect(); show(el, r.left + r.width / 2, r.top); });
document.addEventListener('focusout', () => { tip.hidden = true; });
addEventListener('scroll', () => { tip.hidden = true; }, { passive: true });
```
```css
#tip{position:fixed;z-index:60;pointer-events:none;max-width:320px;padding:8px 11px;border-radius:6px;background:var(--ink);color:var(--bg);font-size:13.5px;line-height:1.45;box-shadow:0 8px 24px rgba(0,0,0,.25)}
[data-tip][tabindex]:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
```
Every element with a tooltip that is not a link or a button gets `tabindex="0"`, so it opens from the keyboard too.

### 4.5. SVG flowchart with a "?" on the steps

Each "?" sits next to the step it explains and answers why, with a data point. Its `aria-label` repeats the tooltip text for screen readers. The tooltip itself comes from 4.4.

```html
<figure class="fig">
  <span class="fig-title">The logic, step by step</span>
  <svg class="fc" viewBox="0 0 760 460" role="img" aria-label="Workflow: when a new email is a booking question, the automation saves a reply draft in Gmail for Tom to check; any other email stays in the inbox untouched.">
    <defs><marker id="fc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="fc-ah"/></marker></defs>
    <rect x="200" y="14" width="260" height="44" rx="22" class="fc-start"/>
    <text x="330" y="41" text-anchor="middle" class="fc-t">New email in the shared inbox</text>
    <line x1="330" y1="58" x2="330" y2="84" class="fc-e" marker-end="url(#fc-a)"/>
    <polygon points="330,86 460,126 330,166 200,126" class="fc-dec"/>
    <text x="330" y="131" text-anchor="middle" class="fc-t">A booking question?</text>
    <line x1="460" y1="126" x2="516" y2="126" class="fc-e" marker-end="url(#fc-a)"/><text x="472" y="117" class="fc-l">no</text>
    <rect x="518" y="96" width="228" height="62" rx="8" class="fc-skip"/>
    <text x="632" y="121" text-anchor="middle" class="fc-t">Leave it for Tom</text>
    <text x="632" y="140" text-anchor="middle" class="fc-s">invoices, suppliers, newsletters</text>
    <line x1="330" y1="166" x2="330" y2="192" class="fc-e" marker-end="url(#fc-a)"/><text x="338" y="185" class="fc-l">yes</text>
    <rect x="200" y="194" width="260" height="44" rx="8" class="fc-box"/>
    <text x="330" y="221" text-anchor="middle" class="fc-t">Save a reply draft in Gmail</text>
    <g class="fc-q" tabindex="0" role="button"
       aria-label="The automation saves a draft and never sends it: in the October test, 2 of 40 emails were sorted into the wrong kind of request."
       data-tip="It saves a draft and never sends it.|In the October test, 2 of 40 emails were sorted into the wrong kind of request: an automatic reply would have answered a question the customer never asked.">
      <circle cx="476" cy="216" r="11"/><text x="476" y="220.5" text-anchor="middle">?</text>
    </g>
    <!-- the rest of the flow continues below -->
  </svg>
  <figcaption>Emails that are not booking questions are left alone. Hover over or tap each <b>?</b> to see why the step is there.</figcaption>
</figure>
```
```css
.fc-t{fill:var(--ink);font:700 14px var(--font-body)}
.fc-s,.fc-l{fill:var(--ink-2);font:12px var(--font-body)} .fc-l{font-weight:600}
.fc-e{stroke:var(--ink-2);stroke-width:1.6;fill:none} .fc-ah{fill:var(--ink-2)}
.fc-start{fill:var(--panel-2)}
.fc-box,.fc-dec{fill:var(--panel);stroke:var(--rule-strong);stroke-width:1.4}
.fc-skip{fill:var(--panel-2);stroke:var(--rule-strong);stroke-dasharray:4 3}
.fc-q{cursor:help} .fc-q circle{fill:var(--accent)} .fc-q text{fill:var(--bg);font:700 14px var(--font-body);pointer-events:none}
.fc-q:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
```

### 4.6. Bilingual page with a language switcher

One SVG holds both languages in its `<text>` elements, instead of two copies of the SVG. Charts drawn in JavaScript redraw on switch so they pick up the new labels.

```html
<div class="lang" role="group" aria-label="Language">
  <button type="button" data-set-lang="en" aria-pressed="true">EN</button>
  <button type="button" data-set-lang="es" aria-pressed="false">ES</button>
</div>
<h2><span data-l="en">Most drafts go out without changes</span><span data-l="es">La mayoría de los borradores sale sin cambios</span></h2>
<svg viewBox="0 0 400 60"><text x="10" y="30" data-l="en">Save a reply draft</text><text x="10" y="30" data-l="es">Guardar un borrador de respuesta</text></svg>
<div class="seg" tabindex="0" data-tip-en="Sent as is: 34 drafts (85%)" data-tip-es="Enviados tal cual: 34 borradores (85%)"></div>
```
```css
html[data-lang="en"] [data-l="es"], html[data-lang="es"] [data-l="en"]{display:none}
.lang{display:inline-flex;padding:3px;border-radius:999px;background:var(--panel-2)}
.lang button{border:0;background:transparent;color:inherit;font:600 14px var(--font-body);padding:6px 14px;border-radius:999px;cursor:pointer}
.lang button[aria-pressed="true"]{background:var(--accent);color:var(--bg)}
```
```js
let lang = 'en';
try { lang = localStorage.getItem('page-lang') || 'en'; } catch (e) {}
function setLang(l) {
  lang = l;
  document.documentElement.dataset.lang = l;
  document.documentElement.lang = l;
  document.querySelectorAll('[data-set-lang]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.setLang === l)));
  document.querySelectorAll('[data-tip-en]').forEach(el => { el.dataset.tip = el.dataset['tip' + (l === 'en' ? 'En' : 'Es')]; });
  try { localStorage.setItem('page-lang', l); } catch (e) {}
  if (typeof drawCharts === 'function') drawCharts();   // charts drawn in JS re-read their labels
}
document.querySelectorAll('[data-set-lang]').forEach(b => b.addEventListener('click', () => setLang(b.dataset.setLang)));
setLang(lang === 'es' ? 'es' : 'en');
```

### 4.7. Today vs. proposed

Same items, same order, an arrow in between. On the left, today's hidden cost in a quieter line; on the right, the new value highlighted. For processes, the same idea becomes a pair of Today and Proposed diagrams, or one figure with a toggle: see `references/visual-forms.md` and the today-and-proposed recipe in `references/motion-and-interaction.md`.

```html
<div class="compare">
  <div class="col">
    <h3>Today</h3><p class="sub">An estimator builds every quote by hand</p>
    <ul class="rules">
      <li><b>Time per quote</b><span>3 h 10 min<span class="cost">about 127 hours a month at 40 quotes</span></span></li>
      <li><b>Quotes with an error</b><span>6%<span class="cost">about 2 of the 40 quotes a month</span></span></li>
    </ul>
  </div>
  <div class="arrowcol" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M2 8h11M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
  <div class="col">
    <h3>Proposed</h3><p class="sub">The agent drafts the quote and the estimator reviews it</p>
    <ul class="rules">
      <li><b>Time per quote</b><span><span class="new">about 25 min</span> of review, about 17 hours a month</span></li>
      <li><b>Quotes with an error</b><span><span class="new">about 1%</span>, fewer than one quote a month</span></li>
    </ul>
  </div>
</div>
```
```css
.compare{display:grid;grid-template-columns:minmax(0,1fr) 40px minmax(0,1fr);gap:16px;align-items:start;margin-top:24px}
.compare .col{background:var(--panel);border:1px solid var(--rule);border-radius:12px;padding:20px}
.compare .sub{color:var(--muted);font-size:14px;margin-top:2px}
.rules{list-style:none;padding:0;margin:14px 0 0;display:grid;gap:12px}
.rules li{display:grid;gap:2px} .rules span{color:var(--ink-2);font-size:14.5px}
.cost{display:block;font-size:12.5px;color:var(--muted)}
.new{font-weight:700;color:var(--accent)}
.arrowcol{align-self:center;color:var(--muted)} .arrowcol svg{width:28px;height:28px}
@media (max-width:760px){.compare{grid-template-columns:minmax(0,1fr)}.arrowcol{justify-self:center;transform:rotate(90deg)}}
```

### 4.8. Animation that tells a case, with a synced list

The figure is drawn in its final state, so it reads without the animation. The animation plays once, replays with a button and is skipped under `prefers-reduced-motion`. Each event has a numbered circle on the chart and the same row in the list, and the two light up together. Here the case is the October test, one email at a time: the line counts the drafts sent as is, and the six emails that needed Tom are the events.

```html
<figure class="run">
  <div class="run-head"><span class="fig-title">The October test, one email at a time</span>
    <button type="button" id="replay">Replay the test</button></div>
  <svg id="run-svg" viewBox="0 0 560 330" role="img" aria-label="Drafts sent as is across the 40 test emails: the count climbs to 34, and the six emails that needed Tom are marked on the line"></svg>
  <ol class="run-events">
    <li data-ev="0"><b>Email 4, rewritten.</b> The customer asked about two trips in one message, and the draft answered only the first.</li>
    <li data-ev="1"><b>Email 9, wrong kind of request.</b> A complaint about a past trip was read as a new booking.</li>
    <!-- one <li> per event, six in all -->
  </ol>
</figure>
```
```js
// `reduced` (prefers-reduced-motion) comes from the skeleton script of 4.13, or from recipe 5.1 in motion-and-interaction.md: declare it once per page
const EV = [{ n: 4 }, { n: 9 }, { n: 15 }, { n: 22 }, { n: 28 }, { n: 35 }];   // the six emails that needed Tom
const sentAt = n => Math.floor(n) - EV.filter(e => n >= e.n).length;         // sentAt(40) === 34
// scales: email number (1-40) to x, emails sent as is (0-40) to y, inside the 560 x 330 viewBox
const W = 560, H = 330, L = 44, R = 20, T = 20, B = 44;
const sx = n => L + (n - 1) / 39 * (W - L - R);
const sy = v => H - B - v / 40 * (H - T - B);
const NS = 'http://www.w3.org/2000/svg';
const add = (parent, tag, attrs, text) => {
  const e = document.createElementNS(NS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (text != null) e.textContent = text;
  parent.append(e); return e;
};
// grid, stepped line, numbered circles #ev0.., cursor #run-cursor, reading #run-read
function drawRun() {
  const svg = document.getElementById('run-svg');
  [0, 10, 20, 30, 40].forEach(v => {
    add(svg, 'line', { x1: L, x2: W - R, y1: sy(v), y2: sy(v), stroke: 'var(--rule)' });
    add(svg, 'text', { x: L - 8, y: sy(v) + 4, 'text-anchor': 'end', 'font-size': 12, fill: 'var(--ink-2)' }, v);
  });
  let d = `M${sx(1)},${sy(sentAt(1))}`;
  for (let n = 2; n <= 40; n++) d += ` H${sx(n)} V${sy(sentAt(n))}`;
  add(svg, 'path', { d, fill: 'none', stroke: 'var(--accent)', 'stroke-width': 2 });
  EV.forEach((e, i) => {
    const g = add(svg, 'g', { id: 'ev' + i, class: 'run-ev' });
    add(g, 'circle', { cx: sx(e.n), cy: sy(sentAt(e.n)) - 16, r: 10 });
    add(g, 'text', { x: sx(e.n), y: sy(sentAt(e.n)) - 12, 'text-anchor': 'middle', 'font-size': 11, 'font-weight': 700 }, i + 1);
  });
  add(svg, 'line', { id: 'run-cursor', y1: T, y2: H - B, stroke: 'var(--ink-2)', 'stroke-dasharray': '3 3' });
  add(svg, 'text', { id: 'run-read', x: L, y: H - 14, 'font-size': 13, fill: 'var(--ink)' });
}
function setStep(n) {
  const x = sx(n), cursor = document.getElementById('run-cursor');
  cursor.setAttribute('x1', x); cursor.setAttribute('x2', x);
  document.getElementById('run-read').textContent = `Email ${Math.floor(n)} · ${sentAt(n)} sent as is`;
  EV.forEach((e, i) => {
    const on = n >= e.n;
    document.getElementById('ev' + i).classList.toggle('on', on);
    const row = document.querySelector(`.run-events [data-ev="${i}"]`);
    if (row) row.classList.toggle('on', on);
  });
}
let raf = 0;
function play() {
  if (reduced) return setStep(40);
  cancelAnimationFrame(raf); let t0 = null;
  const frame = t => { if (t0 === null) t0 = t; const p = Math.min(1, (t - t0) / 6500); setStep(1 + p * 39); if (p < 1) raf = requestAnimationFrame(frame); };
  raf = requestAnimationFrame(frame);
}
drawRun(); setStep(40);
document.getElementById('replay').addEventListener('click', play);
setTimeout(play, 500);
```
```css
.run-events li{opacity:.45;transition:opacity .3s} .run-events li.on{opacity:1}
.run-ev circle{fill:var(--panel-2)} .run-ev.on circle{fill:var(--accent)} .run-ev text{fill:var(--ink-2)} .run-ev.on text{fill:var(--bg)}
```
Two more touches for animations that run continuously: pause them when they leave the screen (`IntersectionObserver`), and redraw them when the theme changes (`MutationObserver` on `data-theme`).

### 4.9. Calculator prefilled with the page's own example

It starts from the example the opening already told, writes the result into an `aria-live` region, and shows real values before the script runs, because they are written into the HTML. Check that those static values match what `calc()` produces on load.

```html
<div class="calc">
  <form id="calc" novalidate>
    <label class="full">Who builds the quote
      <select id="k-mode"><option value="agent" selected>The agent drafts it and an estimator reviews it</option><option value="hand">An estimator builds it by hand, as today</option></select></label>
    <fieldset><legend>Your month</legend>
      <label>Quotes in a month<input id="k-q" type="number" min="0" max="400" value="40" inputmode="numeric"></label>
      <label>Review time per quote<span class="h">in minutes; about 25 in the pilot</span><input id="k-rev" type="number" min="0" max="190" value="25" inputmode="numeric"></label>
    </fieldset>
  </form>
  <div class="out" aria-live="polite">
    <div class="out-big" id="o-h">17 h</div>
    <div class="meter"><i id="o-meter" style="width:13%"></i></div>
    <p id="o-left">of estimator time a month, 110 h less than today</p>
    <p class="small">Times measured on Oakline's own quotes during the pilot.</p>
  </div>
</div>
```
```js
const $ = id => document.getElementById(id);
const BY_HAND = 190;   // minutes per quote today: 3 h 10 min
const iv = (id, lo, hi) => Math.min(hi, Math.max(lo, parseInt($(id).value, 10) || 0));
function calc() {
  const Q = iv('k-q', 0, 400), R = iv('k-rev', 0, BY_HAND);
  const perQuote = $('k-mode').value === 'agent' ? R : BY_HAND;
  const hours = Q * perQuote / 60, today = Q * BY_HAND / 60;
  $('o-h').textContent = `${Math.round(hours)} h`;
  $('o-meter').style.width = (today ? Math.min(100, hours / today * 100) : 0) + '%';
  $('o-left').textContent = perQuote < BY_HAND
    ? `of estimator time a month, ${Math.round(today - hours)} h less than today`
    : 'of estimator time a month, the same as today';
}
['input', 'change'].forEach(ev => $('calc').addEventListener(ev, calc));
$('calc').addEventListener('submit', e => e.preventDefault());
calc();
```

### 4.10. Full list in `details`, with links to the objects

The summary lives in the figure; the full list stays one click away, grouped by case, with links to the real objects (the email and its draft, the record and the comparison sheet). Link only to objects that are not third parties' personal data, or use links with no visible names.

```html
<details class="list">
  <summary>All 6 emails whose draft did not go out as is, by case</summary>
  <div class="tbl"><table>
    <thead><tr><th class="r">Received</th><th>Case</th><th>Open</th></tr></thead>
    <tbody>
      <tr class="grp"><td colspan="3">Rewritten by Tom before sending, 4</td></tr>
      <tr><td class="r">Oct 7</td><td>two trips in one message</td><td class="lk"><a href="#" target="_blank" rel="noopener">email</a> · <a href="#" target="_blank" rel="noopener">draft</a></td></tr>
      <tr class="grp"><td colspan="3">Sorted into the wrong kind of request, 2</td></tr>
      <tr><td class="r">Oct 15</td><td>complaint read as a new booking</td><td class="lk"><a href="#" target="_blank" rel="noopener">email</a> · <a href="#" target="_blank" rel="noopener">draft</a></td></tr>
    </tbody>
  </table></div>
</details>
```
```css
details.list summary{cursor:pointer;font-weight:600;padding-block:6px}
tr.grp td{padding-top:14px;font-weight:700;color:var(--ink-2);border-bottom:1px solid var(--rule-strong)}
.lk a{color:var(--accent);text-underline-offset:2px}
```

### 4.11. Sources and method, with the type of evidence kept distinct

A legend of evidence types at the top, a badge next to each claim, and a closing section that says what was read and what was not. Two more headings worth having on an assessment: "What is not a defect" and "What I did not look at".

```html
<div class="legend" aria-label="Evidence legend">
  <span class="badge code">verified in the code</span><span class="badge inf">inference</span>
  <span class="badge kb">knowledge base</span><span class="badge out">outside the knowledge base, or an estimate</span>
</div>
<section class="block" id="sources">
  <h2>Where each claim comes from</h2>
  <div class="srcs">
    <p><b>Code read.</b> The full prompts of the search results analysis, content, synthesis and strategy stages; the decisive points checked again by hand with <code>git grep</code> on the remote branches.</p>
    <p><b>Limits.</b> The flags are the defaults in the configuration file. "Inference" marks what follows from the code without running it.</p>
    <p><b>What I did not look at.</b> Sign-in with Google, the emails (only their subject lines in the code), Safari on a real iPhone.</p>
  </div>
</section>
```
```css
.srcs{display:grid;gap:10px;max-width:80ch;font-size:15px;color:var(--ink-2)} .srcs b{color:var(--ink)}
.badge.code::before{content:"</> ";color:var(--ink)}
.badge.out{background:var(--panel-2)}
```

### 4.12. Comments on each section and card (capability)

Each section and each card has a Comment button, hidden until the comments capability responds. You must declare the capability when you publish (see the `artifact-capabilities` skill); without it the buttons stay hidden and the page still works.

```html
<section class="block" id="summary" data-comment-target>
  <div class="sec-head"><h2>The site reading holds up, the search results analysis does not</h2>
    <button class="comment-btn" type="button" hidden data-comment-for="summary">Comment</button></div>
</section>
```
```js
if (window.claude && typeof window.claude.use === 'function') {
  window.claude.use('comments').then(cm => {
    if (!cm) return;
    const btns = document.querySelectorAll('.comment-btn');
    btns.forEach(b => {
      b.hidden = false;
      b.addEventListener('click', () => {
        const target = document.getElementById(b.dataset.commentFor) || b.closest('[data-comment-target]');
        cm.openComposer({ element: target }).catch(err => {
          if (['unavailable', 'not_granted', 'capability_disabled', 'capability_removed', 'forbidden'].includes(err && err.code)) btns.forEach(x => { x.hidden = true; });
        });
      });
    });
  }).catch(() => {});
}
```

### 4.13. Skeleton: light and dark tokens, table of contents with scroll-spy, robust scripts

Tokens on `:root`; the dark theme applies both automatically and when forced with `data-theme`. Each script block is isolated, so an error in one chart does not take down the others.

```css
/* neutral placeholders: replace colors and fonts with the brand's or the direction's (references/brand-and-direction.md) */
:root{--bg:#eef1f2;--panel:#fafbfb;--panel-2:#e6eaec;--ink:#0d1b26;--ink-2:#3c4a55;--muted:#5d6a74;--rule:#d3dade;--rule-strong:#aeb9c0;
  --accent:#2753c9;--accent-soft:rgba(39,83,201,.08);--good:#0ca30c;--warn:#fab219;--crit:#d03b3b;--absent:#95a1aa;
  --font-display:"Helvetica Neue",Arial,sans-serif;--font-body:system-ui,-apple-system,"Segoe UI",sans-serif;
  --measure:68ch;--wide:1180px;--gutter:clamp(16px,4vw,40px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0b1117;--panel:#121a21;--panel-2:#1a242d;--ink:#e6edf1;--ink-2:#b0bdc7;--muted:#8a98a3;--rule:#25313b;--rule-strong:#3a4955;--accent:#8fb0ff;--accent-soft:rgba(143,176,255,.12);color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0b1117;--panel:#121a21;--panel-2:#1a242d;--ink:#e6edf1;--ink-2:#b0bdc7;--muted:#8a98a3;--rule:#25313b;--rule-strong:#3a4955;--accent:#8fb0ff;--accent-soft:rgba(143,176,255,.12);color-scheme:dark}
body{background:var(--bg);color:var(--ink);font:16px/1.6 var(--font-body)}
.wrap{max-width:var(--wide);margin:0 auto;padding:0 var(--gutter)}
.toc{display:flex;gap:4px;overflow-x:auto} .toc a.on{color:var(--accent);box-shadow:inset 0 -2px 0 var(--accent)}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
```
```js
function safe(name, fn) { try { fn(); } catch (err) { console.warn('render ' + name + ' failed', err); } }
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;   // the same line as recipe 5.1: keep only one of the two
safe('toc', () => {
  const links = {};
  document.querySelectorAll('.toc a').forEach(a => { links[a.getAttribute('href').slice(1)] = a; });
  const io = new IntersectionObserver(es => es.forEach(e => {
    const a = links[e.target.id]; if (!e.isIntersecting || !a) return;
    Object.values(links).forEach(x => x.classList.remove('on')); a.classList.add('on');
    a.parentNode.scrollTo({ left: a.offsetLeft - 40, behavior: reduced ? 'auto' : 'smooth' });
  }), { rootMargin: '-45% 0px -50% 0px' });
  Object.keys(links).forEach(id => { const s = document.getElementById(id); if (s) io.observe(s); });
});
```
