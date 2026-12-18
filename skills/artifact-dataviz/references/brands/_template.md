# <Brand name>

<!--
How to use this template:
- Copy it to references/brands/<brand>.md (lowercase, hyphens: harbor-travel.md).
- Fill every section from the brand's own sources. Replace every placeholder
  (<...>, #RRGGBB); never guess a value. If a value is unknown, write "unknown".
- Delete these comments once the file is filled in.
-->

**Whose brand**: <the author's own brand | a client: who they are, in one line>
**Use it for**: <which pages: proposals to prospects, reports for the client's team, explainers for their staff...>

## Source of the values

<!--
Where every value below was read, and when. Valid sources: the brand book, the CSS
of the brand's website, a page the brand has approved. A loose description
("dark green and cream, something like Lora") is not a source. If two sources
disagree, say which one wins.
-->

- Brand book: `<path or URL>`, read on <date>
- Website CSS: `<URL>`, read on <date>
- Approved page: see "Reference page" below
- Binding source when they disagree: <brand book | approved page | ...>

Reread this file before each use, and reread the binding source when the page matters: brand values change.

## Colors

| Token | Light | Dark | Role |
|---|---|---|---|
| `--ground` | `#RRGGBB` | `#RRGGBB` | page background |
| `--surface` | `#RRGGBB` | `#RRGGBB` | raised surfaces: figures, cards, table headers |
| `--line` | `#RRGGBB` | `#RRGGBB` | borders and rules |
| `--ink` | `#RRGGBB` | `#RRGGBB` | body text |
| `--ink-muted` | `#RRGGBB` | `#RRGGBB` | captions and secondary text (a tinted neutral, not a mid gray) |
| `--accent` | `#RRGGBB` | `#RRGGBB` | the one accent: the highlighted path, key marks, dots |
| `--accent-text` | `#RRGGBB` | `#RRGGBB` | the accent when used as text or links, adjusted to pass contrast |
| `--data-1`, `--data-2` | `#RRGGBB` | `#RRGGBB` | chart series, only if the brand defines data colors |
| `--good`, `--warn`, `--bad` | `#RRGGBB` | `#RRGGBB` | status colors, separate from the accent, always paired with a word or icon |

Contrast notes: <e.g. "--accent on --ground fails as text in the light theme: use --accent-text for text">

```css
:root {
  /* layout concept in one line */
  --ground: #RRGGBB;
  --surface: #RRGGBB;
  --line: #RRGGBB;
  --ink: #RRGGBB;
  --ink-muted: #RRGGBB;
  --accent: #RRGGBB;
  --accent-text: #RRGGBB;
  --font-display: "<Display family>", <fallback>;
  --font-text: "<Reading family>", <fallback>;
  --font-data: "<Data family>", <fallback>; /* optional */
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --ground: #RRGGBB;
    /* ...the dark values from the table */
  }
}
:root[data-theme="dark"] {
  --ground: #RRGGBB;
  /* ...the same dark values again */
}
/* Light-only brand: delete both dark blocks, add `color-scheme: light;` to :root
   and keep the colors explicit. */
```

## Type

| Role | Family | Weights | Loaded from | Fallback |
|---|---|---|---|---|
| Display (titles) | <family> | <e.g. 600, 700> | <Google Fonts, or font files published with the page> | <closest Google Fonts match> |
| Reading (body text) | <family> | <e.g. 400, 500> | <...> | <...> |
| Data (numbers, small data), optional | <family> | <...> | <...> | <...> |

Notes: <sizes or letter-spacing the brand prescribes, tabular numbers, anything the brand book insists on>

## Light and dark

<!-- Keep the line that applies and describe it. -->

- Born <light | dark>. The other theme: <e.g. "swap ground and ink; darken the accent only where it is text, keep the pure accent for shapes and dots">.
- Or: light only, declared. <Explicit colors so the system theme cannot flip them; no dark blocks.>

## Signature element

<!--
The one detail that makes a page recognizably this brand, and how sparingly to
use it. E.g. "the compass mark from the logo, used as the marker of the highlighted
step and nowhere else".
-->

<signature element and where it may appear>

## Tone and form of address

- Voice: <e.g. "a patient guide" | "formal, numbers first">
- Form of address: <first names and a direct "you" | formal; for Italian pages: tu, voi or Lei>
- Languages: <e.g. English only | English and Italian with a language switch>

## Overrides of the general rules

<!--
Things the skill's general bans discourage that this brand uses on purpose. The
brand wins here. E.g. "monospace for numbers and small data", "rules between
table rows". Write "none" if there are none.
-->

<overrides, or "none">

## Avoid

<!--
What this brand never does: colors, type, image styles, words. E.g. "no
gradients", "never the accent as a background behind text", "don't call
customers 'users'".
-->

<things to avoid>

## Reference page

<!--
An approved page in this brand, if there is one: link, what it shows well, and
whether it may be opened. If it contains personal data of third parties (contact
names, links to CRM records), write "do not open" and rely on the tokens above.
-->

- <title>: <link>. <what to take from it>. <may be opened | do not open: contains third-party data>
