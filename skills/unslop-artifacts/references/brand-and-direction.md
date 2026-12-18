# Brand and visual direction

A page for a client should be recognizable as the client's, and a page that presents the author's work should be recognizable as the author's. Here "the author" is whoever the page is made by: the user, or the agency or company they work for. Neutral text that just follows the system theme does not count as branded: reviewers notice plain white-on-black or black-on-white at once and ask where the brand went. That is why the right format is hand-built HTML, not a Claude Doc.

## How to choose

Decide from facts you can see, in this order:

1. **The user named a style** ("in the style of Harbor Travel", "use our branding", "like the page we made for Oakline"): use that.
2. **The page goes to a client and the client's brand is on record**: a file in `references/brands/`, or brand files in the project (an assets folder, a brand book, `.impeccable.md`, `DESIGN.md`, earlier artifacts for the same client). Use the client's brand.
3. **The page presents the author's work or a proposal** to a client or a prospect: the author's own brand, from its file in `references/brands/`.
4. **None of the above** (a page for the user or a partner, an internal analysis, an abstract concept): a direction taken from the subject (see "No brand: direction from the subject" below).

The brand supplies the palette and the type; the composition stays free and serves the content. If the brand prescribes something the general bans discourage (monospace for data, rules between table rows), the brand wins.

## Recording your brands

Each brand you use more than once gets its own file, `references/brands/<brand>.md`, named in lowercase with hyphens (`harbor-travel.md`, `oakline-windows.md`). Create it from `references/brands/_template.md`. Record the author's own brand first, then the clients you make pages for regularly.

- **Read the values from the brand's own sources**: the brand book, the CSS of the brand's website, a page the brand has already approved. Not from memory, and not from a loose description. When a project note says "dark green and cream, something like Lora" and an approved page says otherwise, the approved page and the brand book win.
- **Write down where each value came from and when you read it.** Reread the brand file before using it, and reread its binding source when the page matters: brand values change.
- **Write the light and dark handling explicitly.** A brand born dark needs a rule for its light version: swap the ground and the text color, and darken the accent only where it is used as text, because a bright accent on a light ground fails contrast as text but still works for shapes and dots. A brand that is light only should say so: declare it (for example with `color-scheme: light`), set explicit colors so the system theme cannot flip them, and use no dark blocks.
- **Record what the brand allows that the general rules ban**, for example monospace for numbers and small data, or rules between table rows. The brand wins there.
- **If the reference page contains personal data of third parties** (contact names, links to CRM records), copy its tokens into the brand file once and mark the page as not to be opened again. The tokens are all you need.

## A client with no brand file

Search the project before inventing anything: folders named `brand`, `assets` or `Brand*`, files such as `DESIGN.md` and `.impeccable.md`, the client's website (colors and type from its public CSS), and earlier artifacts for the same client (`Artifact` with `action: "list"`). If you find the values, propose saving them as `references/brands/<client>.md`. If there is nothing, ask the user whether they want the client's brand or the author's before building a direction from scratch.

## No brand: direction from the subject

1. **Find the metaphor in the subject's world**: a spec sheet for a hardware product, a map for a territory, a railway timetable for a schedule, the search results page for an SEO analysis (down to the blue of result links as the accent), an office form for an administrative process, a musical score for a timed sequence, a departures board for a travel agency's inbox, a shop drawing for a window maker's quote. That metaphor gives you the typeface, the grid, the colors and the one detail only this subject has.
2. **If you need a reference** and the Refero MCP is available, search it (`refero_search_styles`) from three to five different angles, open two or three styles, pick one as the guide and take at most one or two traits from the others (the method of the `refero-design` skill, if installed). Don't average strong references.
3. **Write the direction into `:root`**: four to six named colors, two or three type roles (a display face with personality, a reading face, optionally one for data), and the layout concept in a one-line comment.
4. **Run the template test** (from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky, CC BY 4.0): if you swap the subject's name for another one, does the page still work? Then you haven't decided enough.

## Default looks to avoid unless someone asks for them

These are the models' default choices, and readers recognize them as "made with AI":

- warm cream with a serif and a terracotta accent (the "Claude look"), and its variant with an italic serif display face over a default grotesque;
- near-black with a single acid accent (green, vermilion) and a glow;
- a purple-to-blue gradient, gradient text, frosted glass;
- Inter, Space Grotesk or Playfair as the "safe" choice;
- everything centered, the same medium corner radius on everything, cards with a colored bar on the left;
- thin rules everywhere and dense newspaper columns;
- emoji as icons or as section markers.

If the user explicitly asks for one of these looks, build it: their words win.

## Two rules that hold with any brand

- **One accent**, used in few places. Status colors (good, warning, critical) are separate from the accent and always come with a word or an icon.
- **Chosen neutrals**, not mid grays: a gray with a slight tint toward the accent looks intentional.
