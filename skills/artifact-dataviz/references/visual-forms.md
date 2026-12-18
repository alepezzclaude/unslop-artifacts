# Visual forms

For each concept in the outline, pick the form that shows the mechanism, not just its name (the rule from the `artifact-diagramming` skill, if available in your environment). If a sentence says it faster, write the sentence; but in this kind of artifact almost every section has a figure.

## Contents

1. Which form for which concept
2. Styled flowcharts (the default for processes)
3. The real thing, rebuilt in HTML
4. Data charts
5. Explorable explanations
6. Phone

## 1. Which form for which concept

| The concept is... | Form | Notes |
|---|---|---|
| A process, an automation, a workflow | Styled flowchart with a guided tour | Section 2; recipe 5.2 in `references/motion-and-interaction.md` |
| Who does what in a process (person, system, customer) | Swimlane flowchart, one lane per actor | The handoff from one lane to another is the point to explain |
| How it is today and how it will be | The same figure in two states, with a toggle (recipe 5.9), or side by side | Only what really changes moves; everything else stays still |
| A loop (an agent that reasons, acts, observes) | A ring with a dot traveling around it and the steps lighting up | Next to it, a table of the rounds in a concrete example |
| Where the data comes from and where it goes | Data flow diagram with arrows that carry a verb ("reads", "writes", "every 2 minutes") | The traveling dot (5.3) shows the direction |
| A quantity out of a total (34 of 40, 6 of 100) | Unit chart (waffle): one square per item | More honest than a donut for small numbers |
| Time or money before and after | Two bars on the same scale, with the difference written out | For volumes that vary, a "what if...?" slider (5.7) |
| A trend over time | Line or bars (the `dataviz` skill, if available in your environment) | Annotate in the chart the events that explain the changes |
| Flows with quantities (leads per channel, emails by type) | Sankey (d3-sankey) | The widths are the numbers: no decoration |
| A choice between options | A matrix, or the mechanisms compared side by side | Draw the difference, not one disconnected box per option |
| A plan over time | Timeline or light Gantt | Today marked, dependencies as arrows |
| A structure (system, CRM, architecture) | Block diagram with labeled relationships | For large systems, zoom levels |
| A hierarchy or a composition | Treemap, or a nested list with bars | |
| A judgment on several parts (audit, review) | Table with a verdict per row (good, needs work, redo) in color + word | The natural backbone of an audit or review page |
| An abstract concept to make felt (pitch, opening) | A single generative moment (p5, shader, three.js) that speaks about the subject | Once per page, at the opening (recipes 5.10-5.12) |

## 2. Styled flowcharts

Process flowcharts are drawn in the style of the page, not Mermaid-like. A Mermaid diagram, or a set of identical boxes joined by gray arrows, looks generated; a flowchart drawn in the page's own style tells the story of the process.

**What makes it readable:**

- **The main path is visible at once**: a heavier stroke or the accent color on the path most cases take; secondary branches (exceptions, errors) quieter.
- **The human step stands out** when it matters (who reviews, who approves): a different shape, the accent color, a label with the role.
- **Arrows carry a verb or a condition**: "if it's a complaint", "draft in Gmail", "every 2 minutes". Unlabeled arrows only say "these are related somehow".
- **Different shapes for different things**, few and consistent: incoming event, automatic step, decision, person, result. A legend only if the encoding repeats.
- **Alignment to a grid**: same spacing, same baselines. Offsets done by eye look like noise.
- **A "?" on the step** that explains the why, where needed (recipe 5.8), and the guided tour (5.2) when there are more than five steps.
- **A caption underneath**, one or two sentences on what the figure shows; long explanations go in the paragraph, not inside the drawing.

**Two ways to build one:**

- **Linear or nearly linear process** (3-8 steps, at most one branch): HTML nodes in a grid, horizontal on desktop and vertical on phones, with connectors drawn in CSS. It adapts to any width on its own and the text stays real text.
- **Branching process** (several branches, loops, lanes): hand-written SVG with a `viewBox`, plus a second, vertical version for phones shown below 600 px. Don't leave a wide diagram that has to be scrolled sideways.

Responsive linear flowchart (tested at 1280 and 390 px):

```html
<ol class="flow-steps" aria-label="The path of an email">
  <li><span class="kind">Arrives</span><strong>An email in the shared inbox</strong><span>checked every 2 minutes</span></li>
  <li><span class="kind">Automatic</span><strong>The AI reads it</strong><span>and recognizes what kind of request it is</span></li>
  <li class="human"><span class="kind">Person</span><strong>Tom reviews it</strong><span>fixes it if needed and sends it</span></li>
  <li><span class="kind">Result</span><strong>The customer gets the reply</strong><span>in the same thread</span></li>
</ol>
<style>
  .flow-steps { list-style: none; padding: 0; margin: 0; display: grid; grid-auto-flow: column; grid-auto-columns: minmax(0, 1fr); gap: 2.25rem; counter-reset: p; }
  .flow-steps li { position: relative; display: grid; gap: .25rem; align-content: start; padding: 1rem 1.1rem; border-radius: 10px; background: var(--surface); min-width: 0; }
  .flow-steps li strong { font-size: 1.05rem; line-height: 1.25; }
  .flow-steps li span { color: var(--muted-fg, inherit); font-size: .92rem; }
  .flow-steps .kind { font-size: .8rem; font-weight: 600; color: var(--accent); }
  .flow-steps li.human { background: var(--accent); color: var(--on-accent); }
  .flow-steps li.human span, .flow-steps li.human .kind { color: inherit; }
  /* connector: an arrow in the gap between one step and the next, in the page's color (not currentColor: the human step has light text, and its arrow would take that color) */
  .flow-steps li + li::before { content: ""; position: absolute; left: -1.85rem; top: 50%; width: 1.4rem; height: 2px; background: var(--fg); opacity: .5; }
  .flow-steps li + li::after { content: ""; position: absolute; left: -.6rem; top: calc(50% - 4px); border: 5px solid transparent; border-left-color: var(--fg); opacity: .5; }
  @media (max-width: 640px) {
    .flow-steps { grid-auto-flow: row; gap: 1.75rem; }
    .flow-steps li + li::before { left: 1.5rem; top: -1.45rem; width: 2px; height: 1.1rem; }
    .flow-steps li + li::after { left: calc(1.5rem - 4px); top: -.45rem; border: 5px solid transparent; border-top-color: var(--fg); }
  }
</style>
```

For branches, add a line under the step that splits, listing the cases ("If it's a complaint: no draft, Sara gets a ping on Slack"), or switch to SVG.

## 3. The real thing, rebuilt in HTML

The strongest proof of a process is its result: the customer's email and the draft it produces, the formatted quote, the Slack notification, the WhatsApp message, the CRM record. Rebuild it in HTML and CSS as an object on the page (not as a screenshot), with plausible content that is labeled as an example.

- **Faithful enough**: the recognizable structure (sender, subject, body; quote header, line items, total), not a pixel-for-pixel copy of Gmail's interface.
- **Side by side or in sequence**: the request on the left, the result on the right; on a phone, one below the other.
- **Annotated**: two or three callouts on the result that connect what you see to what the text explains ("the packages come from the 2027 Price List sheet", "the dates are the ones the customer asked for").
- **No real personal data**: invented, plausible names and addresses, marked as an example ("Example with made-up data").
- One or two per page are enough: this is the moment the reader thinks "oh, so that's what I'll get".

## 4. Data charts

For bars, lines, areas, heatmaps and numbers, load the `dataviz` skill (if available in your environment) and follow its procedure (form, color by function, palette validator, thin marks, hover). On top of that, for these artifacts:

- **Direct labels** on the series instead of a legend when there are few series; the caption says what the chart counts, the period, and what the colors mean.
- **The message in the chart title**, not the variable name: "Drafts sent grew every week in October".
- **Annotations inside the chart** for the events that explain a change (the day the workflow changed, the call where it was decided).
- **Honest encoding**: areas proportional to values, bars starting from zero, no dual axis.
- **Measured and estimated are visibly different**: a solid line for measured data, dashed and lighter for projections and estimates, with the label inside the chart ("projection if the trend holds, not a measurement"), not in a footnote.
- **The scale is a choice, and you state it**: linear or logarithmic depending on the message, plus one sentence on what the scale flattens ("everything before 2025 sits flat along the bottom").
- **A simple chart in hand-written SVG** when a few bars are enough; d3 or Observable Plot when you need scales, axes and transitions.

## 5. Explorable explanations

When the page explains a mechanism that depends on a variable (volumes, prices, thresholds, times), follow the pattern of Bret Victor's and Nicky Case's *explorable explanations*: the idea in one sentence, a control the reader can move, the result changing right before their eyes, and text that comments on what they are seeing. Open with the real values of the case, not with the slider at zero. Examples: how many hours the quoting agent frees up at Oakline Windows with 20, 40 or 80 quotes a month; how the margin changes with the price per unit; how many emails at Harbor Travel end up in "other" when the threshold is stricter.

## 6. Phone

Artifacts are often reviewed on a phone, and that is where the people who receive the link open them.

- Diagrams: a vertical version below 600-640 px (section 2), never sideways scrolling as the only way to read them.
- Wide tables: inside a container with `overflow-x: auto`, with the first column pinned (`position: sticky; left: 0`) and a hint that it scrolls; with more than four columns, consider a card view on the phone.
- Interactions: targets of at least 44 px, tap instead of hover, no dragging that blocks page scrolling.
- Text in figures: never below 12 px at phone width; if a scaled-down SVG makes the text unreadable, you need the vertical version.
