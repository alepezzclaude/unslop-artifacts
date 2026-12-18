# Page contract

The platform rules a page must respect to publish and render correctly as a claude.ai artifact. If your environment provides Claude's built-in `artifact-design` skill, load it instead: it is the authoritative and current version of these rules. This file is a summary for other environments, written on 2026-12-03; for a plain self-contained HTML page outside claude.ai, the CDN and frame rules are recommendations rather than requirements.

## Contents

1. The file
2. External resources (CSP)
3. What the viewer's frame blocks
4. Themes
5. Layout and phone
6. Motion and states
7. Storage

## 1. The file

- Author the page as `.html`. When publishing to claude.ai, the platform wraps it in its own skeleton (doctype, `<head>` with charset and viewport, a small reset), so write only the content: your `<title>`, your `<style>`, your markup and scripts. A page meant to be opened as a standalone file needs its own `<!doctype html>` and viewport meta; `scripts/screenshot.mjs` adds a skeleton when the file has none.
- Put the `<title>` near the top (the first 8 KB are scanned). It is the page's name in the tab and the gallery: a short noun phrase of two to four words, specific to the subject, never a category label and never “Name: explanation”. The explanation goes in the publish description.
- Keep the rendered page at 16 MB or less, embedded `data:` URIs included.

## 2. External resources (CSP)

- Scripts load only from `https://cdnjs.cloudflare.com` (preferred), `https://cdn.jsdelivr.net/npm/`, `https://unpkg.com`, `https://cdn.tailwindcss.com` and `https://code.jquery.com`. Everything else is blocked silently, including other CDNs.
- Pin every library to an exact version that is at least two weeks old (`gsap/3.15.1/…`, `three@0.170.0`), never `@latest`, a range or a bare name. Load the UMD build before the inline script that uses its global, or use ES modules with an import map pointing at the same hosts.
- Stylesheets load only from Google Fonts (`fonts.googleapis.com`, with font files from `fonts.gstatic.com`). A library's CSS must be pasted inline. A font from anywhere else must be embedded as a `@font-face` data URI. Always declare a real fallback stack.
- `fetch`, XHR and WebSocket to other sites are blocked: put data in the page, or publish data files next to it and fetch them with relative URLs.
- Mermaid diagrams render natively (`<pre class="mermaid">`), no library needed. This skill still prefers styled hand-drawn flowcharts (`visual-forms.md`).

## 3. What the viewer's frame blocks

- No `alert()`, `confirm()` or `prompt()`: build confirmations into the page.
- No `window.print()` and no download links (`<a download>` and script-driven saves do nothing): never offer “Print” or “Save as PDF” buttons.
- No embedding of other sites (`<iframe>`, `<embed>`, `<object>`): link out with a real `<a href>`, which opens in a new tab.
- `mailto:` and `tel:` links are unreliable: show the address or number as selectable text too.
- Forms work as page UI, but handle `submit` in script with `preventDefault()`; never post to another site.
- Clipboard writes work inside a click handler; catch the rejection and fall back to selecting the text.
- Only a plain `#name` hash survives in the shared link (ASCII letters, digits, hyphens). Avoid ids that the host reserves: `settings`, `sidebar`, `customize`, `upgrade`, `downloads`, `comment-*`.
- Sound only starts after the viewer interacts; camera, microphone, location and similar device APIs are refused unless the platform grants a capability.

## 4. Themes

The page renders in the viewer's theme, which has three states: explicitly light, explicitly dark (a `data-theme` attribute on the root element), or “system” with no attribute, where only `prefers-color-scheme` tells them apart. Define every color as a token, all of them first on bare `:root`, then redefine them for dark mode twice:

```css
:root { --bg: …; --fg: …; --accent: …; }                                   /* every token, light values */
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg: …; --fg: …; --accent: …; color-scheme: dark } }
:root[data-theme="dark"] { --bg: …; --fg: …; --accent: …; color-scheme: dark }   /* same dark values */
body { background: var(--bg); color: var(--fg) }
```

- `body` always sets an explicit background: the host paints its own ground behind a transparent page.
- No component uses a literal color that only works in one theme. Design the dark theme with care rather than inverting the light one.
- A page that deliberately commits to one look (a dark brand, a printed-paper look) may skip the dark blocks, but still sets every color explicitly, plus `color-scheme: dark` on `:root` if the look is dark.

## 5. Layout and phone

- The page must work at about 390 px wide and the body must never scroll sideways. Only wide tables, code and diagrams may be wider, each inside its own `overflow-x: auto` container (and this skill asks for a vertical version of diagrams on phones instead).
- Keep a side gutter of at least 16 px that also clears the phone's safe areas: `padding-left: max(16px, env(safe-area-inset-left, 0px))` and the same on the right, set once on `body` or the outer wrapper, with vertical padding via `padding-block`. If you add `<meta name="claude:viewport-fit-sides" content="cover">`, you must use exactly these two paddings.
- Give flex and grid children that hold text, tables or code `min-width: 0`; give images and aspect-ratio boxes `max-width: 100%`.
- A sticky header uses `top: env(safe-area-inset-top, 0px)`, not `0`. Anything fixed to an edge adds that edge's safe-area inset to its padding.
- Size the opening to its content, not to `100vh`.

## 6. Motion and states

- Respect `prefers-reduced-motion`: the reduced version shows the finished composition.
- The page is complete at rest: nothing meant to be read waits at `opacity: 0` for a scroll observer or a script. The first still frame is what a thumbnail, a shared link and a skimming reader see.
- Give keyboard focus a visible state, close every non-void element, give form controls stable ids.

## 7. Storage

`localStorage` and similar work, but only in that viewer's browser, and can be empty or throw (private windows, previews). Wrap every access in try/catch, render correctly without it, and use it only for per-viewer conveniences (a remembered tab or language). State that must be shared or must persist reliably needs a platform capability, not browser storage.
