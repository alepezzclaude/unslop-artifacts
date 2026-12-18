# Sources and references

Where this skill's rules come from, and where to look when you need an idea. Gathered on 2026-12-03 from the social posts reviewed while building the skill (section 7), from a search of what people posted between November 3 and December 3, 2026, and from the design skills it draws on. Links were verified on 2026-12-03; repository star counts are as GitHub showed them that day.

## Contents

1. Final anti-slop checklist
2. Skills and kits this skill draws on
3. Galleries and sites for ideas
4. Explorable explanations and visual journalism
5. Techniques from "cinematic" pages
6. What not to use
7. Posts reviewed while building this skill

## 1. Final anti-slop checklist

Read it before publishing, together with the output of `scripts/check.py`. It combines the 20 commands from Julian Xu's reel "20 tricks to UNSLOP your site" with the template test from unslop.

- One accent color; text in solid colors, no gradient text.
- One primary action, if the page asks for one.
- No extra containers: no card inside a card, no box whose only job is to "separate" things.
- No decorative icons and no fake badges (an invented "★ 4.9" or "10k+ customers").
- No vanity metrics: every highlighted number is a result that matters, with its period and base.
- Specific copy instead of filler: the name of the thing, the number, the example.
- Every claim has its evidence close by (a figure, an example, a link).
- Detail on demand (`<details>`, "?" tips, tabs) instead of walls of secondary text.
- Related elements grouped and aligned; competing type styles reduced to one scale.
- Internal labels and metadata kept off the page (see the part of `references/writing.md` on keeping your working process out of the page).
- A distinctive name for the page, not a category.
- The template test: if you swap in another subject's name, does the page still work? Then it is not committed enough.

Credits: adapted from Julian Xu's reel "20 tricks to UNSLOP your site" (Instagram, December 2026) and from unslop by Damir Sokolovsky (https://github.com/heydamir/unslop), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The items were condensed and reworded for single-page artifacts; the template test is unslop's.

## 2. Skills and kits this skill draws on

| Source | What it contributes | Where to find it |
|---|---|---|
| `artifact-design`, `artifact-diagramming`, `dataviz` (built into Claude) | The page contract; diagrams that show the real mechanism; the chart procedure with a palette validator | Load them as `SKILL.md` says |
| **taste-skill v2** by Leonxlnx (about 125k stars, MIT), https://github.com/Leonxlnx/taste-skill | A dated register of AI "tells", copy rules, and motion timings and curves measured on 99 Awwwards sites | In the repo, folder `skills/taste-skill/references/` (the copy and tells files, `motion.md`; paths checked on 2026-12-18). The skill inside is named `design-taste-frontend` |
| **Impeccable** by Paul Bakaus (about 121k stars, Apache-2.0), https://github.com/pbakaus/impeccable | A quality floor (contrast, states, browser surfaces such as text selection and scrollbars); bans (eyebrows, hero metrics, gradient text, a colored left border); a "Read" mode for pages meant to be understood | In the repo: `.claude/skills/impeccable/reference/craft-floor.md`, `mode-read.md` and `animate.md`. It has no documented path for single-file artifacts (issue #1668 in its repo): borrow its principles, not its pipeline |
| **unslop** by Damir Sokolovsky (about 25k stars, CC BY 4.0), https://github.com/heydamir/unslop | A catalog of slop signals, each with its fix; a direction written in five lines; nine passes in order (spacing, color, icons, copy, type, layout, details, images, motion); the template test | Not bundled with this skill. To use the whole thing: `claude plugin marketplace add heydamir/unslop`, then `claude plugin install unslop@heydamir`. Credit the author for every adaptation |
| **motion-kit** and its `motion-designer` skill by Hugh Minh Phan (MIT), https://github.com/hughminhphan/motion-kit | Named curves, each with a character; duration set by distance and weight; lead and follow with uneven delays; exits faster than entrances; text that simply appears | Summarized in `references/motion-and-interaction.md`. Its `motion-kit.js` (20 KB, loaded after GSAP) can be pasted inline when you need long timelines. It is built for paused timelines, so on a page start it with `tl.play()` or tie it to scroll |
| **Refero Styles** (over 2,000 design systems from real products), https://styles.refero.design | Visual directions with palette, typography and rules | If you have the Refero MCP: `refero_search_styles` and `refero_get_style`. Refero's `refero-design` skill adds a research method on top |
| **HyperFrames** (HeyGen) | Animation blueprints (dataviz-countup, comparison-split, camera-journey) and a path from artifact to video | The `hyperframes` skills. Watch out: its adapters ship exactly the defaults that look AI-made (power3.out easing, 0.6 s duration, a 24 px rise, 0.08 s stagger). Override them with the motion-kit rules |
| Others cited often | UI UX Pro Max (palettes and font pairings by industry), Emil Kowalski (micro-interactions), Vercel web-design-guidelines (final review), frontend-slides (HTML decks) | As references only |

## 3. Galleries and sites for ideas

Use them to pick an interaction or a direction and learn its name, never to copy.

- **Single pages and interaction**: One Page Love (https://onepagelove.com), Awwwards (https://www.awwwards.com), A1 Gallery and its animated sites (https://www.a1.gallery/style/animated).
- **Micro-interactions done well**: jhey.dev, joelcalifa.com, joshpuckett.me.
- **Authored 3D and WebGL**: lusion.co, igloo.inc; official examples at threejs.org/examples and threejs.cc.
- **Moodboards**: Cosmos (https://www.cosmos.so), Mindsparkle Mag (https://mindsparklemag.com). Inspiration only, no API.
- **Real interfaces**: Refero (through its MCP), Mobbin.
- **Free fonts with character**: Google Fonts (the only stylesheet host allowed in artifacts); Fontshare fonts have to be embedded as base64 `@font-face`.

### Component, effect and chart catalogs: look, then rebuild by hand

These come from the posts in section 7. Almost all of them are React components: you cannot paste them into an artifact, but they help you pick an effect or a chart by name and see what it looks like done well. Then rebuild it in HTML, SVG or canvas with the recipes in `references/motion-and-interaction.md` and the procedure of the `dataviz` skill.

| Catalog | What to look at | How to bring it into an artifact |
|---|---|---|
| **Bklit UI** (https://bklit.com/docs, MIT) | 19 animated chart types on a dark background: area, bar, candlestick, choropleth, combo, funnel, gauge, heatmap, live line, pie, profit and loss, radar, radial, ring, Sankey, scatter, sparkline, sunburst | An aesthetic reference for the chart (proportions, labels, entrance); build it in SVG or d3 (d3-sankey for the Sankey) |
| **Kokonut UI** (https://kokonutui.com, MIT) | About 120 components: text effects, backgrounds, animated buttons and cards, AI interface elements | Pick the effect and rewrite it in plain CSS and JavaScript |
| **ShaderGradient** (https://shadergradient.co/customize, MIT) | Animated 3D gradient backgrounds tuned with sliders (plane, sphere, water; noise, speed, grain) | Choose colors and parameters in the editor, then rebuild the effect with the full-screen shader recipe in `references/motion-and-interaction.md`. Use it only when the direction calls for it: blobs behind the opening are an AI tell |
| **Motion** (https://motion.dev, MIT) | Examples of interface animation: enter on view, gestures, layout, scroll-linked effects | Loads without a bundler (`https://cdn.jsdelivr.net/npm/motion@14.14.0/dist/motion.js`, global `Motion`), but for an artifact CSS and the Web Animations API are almost always enough |
| **Refero Styles** (https://styles.refero.design) | Over 2,000 design systems extracted from real products, with palette, typography and rules | With the Refero MCP (`refero_search_styles`) it is the fastest way to set a direction when there is no brand (`references/brand-and-direction.md`) |
| **Cosmos** (https://www.cosmos.so) | Moodboards, such as the collection of animated navbars and menus from the post | Inspiration only: describe the idea in the page plan |
| **Dieline, Mindsparkle Mag, Really Good Emails** | Packaging; branding, web and motion; emails sorted by goal | Inspiration for a direction, or for rebuilding an email as "the real thing" |
| **Lummi** (https://www.lummi.ai) | Generated photos under a free license that covers commercial use | Only when there is no real photo and you need a mood image; download it by hand and upload it as an asset |

## 4. Explorable explanations and visual journalism

The closest model for an artifact that shows and tells.

- Bret Victor, "Explorable Explanations": https://worrydream.com/ExplorableExplanations/
- Nicky Case: a definition (https://explorabl.es/faq/) and a method (https://blog.ncase.me/how-i-make-an-explorable-explanation/)
- Red Blob Games: https://redblobgames.com
- The Pudding (https://pudding.cool) and New York Times graphics for scrollytelling; Federica Fragapane for care with detail in data visualization.
- Lisa Charlotte Muth's guidelines at Datawrapper on color, labels and choosing a chart: https://www.datawrapper.de/blog
- Awesome explorables: https://github.com/blob42/awesome-explorables

## 5. Techniques from "cinematic" pages

From Viktor Oddy's tutorial (MotionSites) reposted on X, checked frame by frame. They suit an opening or a proposal that has to make an impression, not a process explainer.

- **The spec decides the result**: exact fonts, hex colors, layout and animation described in detail. Lock the style on one section first, then ask to extend it "in the style already established".
- **Background video with no overlay** (`autoplay muted loop playsinline` with a `poster`), with the text placed in space left empty on purpose in the footage. In artifacts, upload the video as an asset (15 MB max per file).
- **A fixed subject with blocks of text scrolling around it**, no cards.
- **Scroll-linked video** over about 1 to 1.25 screen heights. It only plays without stutter if every frame is a keyframe (`ffmpeg -g 1`) or if the frames are pre-decoded onto a canvas.
- **A background color sampled from the video** and used for every section, so the video blends into the page, with a soft fade from the video to the solid color.
- **`mix-blend-mode: difference` over a video**: put the video in a container with `isolation: isolate`, or Chrome shows a gray rectangle.
- **An extreme example**: "The Last Boring Slide" (https://claude.ai/artifact/Cy2d8Vn63CnzCtonA1LSah), a talk of about eight minutes in thirteen procedural WebGL scenes, with no interface beyond what the presenter needs. Its directing lessons, and what not to copy from it, are in `references/presentations.md`.

## 6. What not to use

- **Code from React-only component libraries** (Kokonut UI, Bklit UI, ShaderGradient): it cannot be pasted into an artifact. The catalogs are still worth browsing; see the table in section 3.
- **Paid assets and prompt packs** (MotionSites, Higgsfield), and generated photos where the real thing is needed: in the comments on those posts, they are exactly what people criticized.
- **External hosting tools and agents** (Manus): sponsored in the posts, and of no use for a single page.
- **Chrome-only CSS features** that some guides recommend (`@function`, `calc-size()`, `corner-shape`): an artifact has to hold up in Safari and Firefox too.

## 7. Posts reviewed while building this skill

| Post | What it shows | What made it into the skill |
|---|---|---|
| Julian Xu, "20 tricks to UNSLOP your site" (Instagram, Dec 2, 2026) | A sloppy page cleaned up one command at a time | The checklist in section 1. The original skill is shared only by DM; unslop is the public alternative |
| Alessandra (cassiopea.cosmos), Cosmos (Nov 13, 2026) | A collection of navbars and menus on Cosmos | Cosmos among the galleries |
| Hugh Minh Phan, "how to remove the AI-ness from claude motion graphics" (Nov 5, 2026) | The same animations with HyperFrames presets and with After Effects-style curves | The motion-kit rules and curves in `references/motion-and-interaction.md` |
| Rob (vibecode.rob), "3 years of vibe coding" (Sep 3, 2026, sponsored) | Motion.dev, Bklit UI, Kokonut UI, Manus | Only Motion, as a lightweight option; the rest is React or sponsored |
| Learnn, "5 siti per le inspo", five sites for inspiration (Aug 31, 2026) | Dieline, Cosmos, Mindsparkle, Really Good Emails, Lummi | Galleries for ideas |
| Matt (lilvb.builds), "3 websites" (Oct 1, 2026, sponsored) | Refero Styles, Manus, ShaderGradient | Refero as a tool for setting a visual direction |
| Viktor Oddy via twetsfyp, "cinematic" sites built with Claude (X, Jul 3, 2026) | A step-by-step build of a site with video, pinning and scroll | The techniques in section 5 and the lesson about detailed specs |
