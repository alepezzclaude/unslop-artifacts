# Presentations

Use this when an artifact will be projected on a call ("I'm walking them through it on Monday's call") or must also work as a presentation. Most of the directing lessons come from an analysis of "The Last Boring Slide" (https://claude.ai/artifact/Cy2d8Vn63CnzCtonA1LSah), a public artifact by an outside author: a talk of about eight minutes in thirteen scenes, all drawn in WebGL. It is an extreme exercise in style; what this file keeps are the directing choices that also work in a plain page, and section 5 says what not to copy.

## Contents

1. Page or presentation: both at once
2. How to write a presentation
3. The engine: scroll reading plus a "Present" mode (tested)
4. Directing lessons from "The Last Boring Slide"
5. What not to copy

## 1. Page or presentation: both at once

The same artifact is usually projected first and then sent as a link, and whoever receives it opens it alone, often on a phone. That is why the base form stays a page you read by scrolling, complete at rest as the `artifact-design` skill (if available in your environment) requires. Presentation mode is layered on top with a "Present" button: one scene at a time, full screen, the beats appearing one after another, speaker notes on demand. The engine in section 3 does exactly this, with no libraries.

A slides-only deck (no reading mode) makes sense only when the user explicitly asks for one; even then, use HTML text, not text drawn inside a canvas.

## 2. How to write a presentation

- **One scene, one idea.** Each scene carries a single concept. In "The Last Boring Slide" each scene's internal title is one to four words long, and there is one sentence on screen per beat.
- **Two levels of text.** One big sentence (two to ten words, three lines at most) and at most one small line underneath with the source, the basis of the number or the caveat. The rest of the explanation goes in reading mode and in the notes.
- **Honesty inside the graphic.** "Illustration", "an example, not a forecast", "if the trend holds", the estimated part of a line drawn dashed: these go on the slide, not in a note.
- **Narrative arc.** Hook, data, why it happens, how big it is, what it means for the audience, the turn (in the talk it comes at about 72% of the running time), the ask or closing question, recap. For a client proposal: their problem with their numbers, how it would work, what changes for them, what it takes to start.
- **Speaker notes written as a script.** One note per beat, with stage directions in parentheses kept apart from the lines to say ("(Let them read the title, then move on.)"), and ready answers to the two or three predictable objections ("If they ask whether any email goes out on its own: no, never."). On the page they stay hidden; they open with the N key or the button.
- **Analogies that are calculated, not evoked.** If a number is abstract, translate it into a size people can see, with a calculation that holds up to questions (in the talk: one degree of error is 17 cm at 10 meters and 6,700 km on the Moon). Write the calculation in the notes.

## 3. The engine: scroll reading plus a "Present" mode

Tested in December 2026 at 1280 and 390 px, light and dark themes: beats forward and back, scene changes with a fade (the leaving scene stays on top while it fades out), ten "next" presses in a row without overlapping scenes, the deep link `#test-2`, and exit back to reading mode. It uses the page tokens `--bg`, `--fg`, `--muted`, `--accent`, `--on-accent`, `--surface` and `--c-land` (the entrance curve from `references/motion-and-interaction.md`).

Each scene is a `<section class="scene" id="...">`. Ids use lowercase ASCII letters, digits and hyphens. On claude.ai, some URL fragments are reserved by the artifact page itself, so never use `settings`, `sidebar`, `customize`, `upgrade`, `downloads` or `comment-*` as a scene id. Elements that appear beat by beat get `data-beat="1"`, `"2"`... Notes go in an `<aside class="note">` inside the scene.

```html
<section class="scene" id="opening">
  <h2 data-beat="1">Every email arrives with a draft already written</h2>
  <p data-beat="2">The automation reads the emails in the shared inbox and prepares the reply in Gmail; someone on the team reviews it and sends it.</p>
  <p class="source" data-beat="2">Tested on 40 real emails from October</p>
  <aside class="note">(Let them read the title, then move on.)
If they ask whether any email goes out on its own: no, never.</aside>
</section>
```

Controls, once, at the bottom of the page:

```html
<button type="button" class="present-start">Present</button>
<nav class="deck-bar" aria-label="Presentation">
  <button type="button" data-deck="back" aria-label="Back">‹</button>
  <span data-deck="status" aria-live="polite"></span>
  <button type="button" data-deck="next" aria-label="Next">›</button>
  <button type="button" data-deck="notes" aria-label="Speaker notes">N</button>
  <button type="button" data-deck="exit" aria-label="Exit presentation">✕</button>
</nav>
<div class="deck-notes" aria-live="polite"></div>
```

Engine CSS (the regular page stays as it is; everything else applies only under `html.presenting`):

```css
/* --- engine: presentation mode --- */
.present-start{position:fixed;right:max(16px,env(safe-area-inset-right,0px));bottom:calc(16px + env(safe-area-inset-bottom,0px));z-index:20;padding:.6rem 1rem;border:0;border-radius:999px;background:var(--accent);color:var(--on-accent);font:600 .95rem system-ui;cursor:pointer}
.deck-bar,.deck-notes{display:none}
html.presenting,html.presenting body{height:100%;overflow:hidden}
html.presenting .present-start{display:none}
html.presenting .scene{display:none;position:fixed;inset:0;max-width:none;margin:0;padding:clamp(24px,6vh,72px) clamp(24px,7vw,120px);box-sizing:border-box;overflow:auto;background:var(--bg)}
html.presenting .scene.current{display:block}
html.presenting .scene.leaving{z-index:2}
html.presenting [data-beat]{transition:opacity 420ms var(--c-land),translate 420ms var(--c-land)}
html.presenting [data-beat].later{opacity:0;translate:0 .6em;pointer-events:none}
html.presenting .deck-bar{display:flex;gap:.75rem;align-items:center;position:fixed;right:max(16px,env(safe-area-inset-right,0px));bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:30;font:500 .9rem system-ui;color:var(--muted);font-variant-numeric:tabular-nums}
.deck-bar button{border:0;background:var(--surface);color:var(--fg);width:2.4rem;height:2.4rem;border-radius:50%;font-size:1.1rem;cursor:pointer}
html.presenting.with-notes .deck-notes{display:block;position:fixed;left:0;right:0;bottom:0;z-index:25;max-height:34vh;overflow:auto;padding:14px max(20px,env(safe-area-inset-right,0px)) calc(56px + env(safe-area-inset-bottom,0px)) max(20px,env(safe-area-inset-left,0px));background:var(--fg);color:var(--bg);font-size:1rem;white-space:pre-line}
.scene aside.note{display:none}
@media (prefers-reduced-motion:reduce){html.presenting [data-beat]{transition:none}}
```

Script:

```html
<script>
(() => {
  const html = document.documentElement;
  const scene = [...document.querySelectorAll('.scene')];
  const beats = s => Math.max(1, ...[...s.querySelectorAll('[data-beat]')].map(e => +e.dataset.beat));
  const status = document.querySelector('[data-deck="status"]'), notes = document.querySelector('.deck-notes');
  let i = 0, b = 1, leaving = null, leavingScene = null;
  const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  // the leaving scene stays on top while it fades; a new change closes it at once
  const closeLeaving = () => { if (!leaving) return; leaving.cancel(); leavingScene.classList.remove('current', 'leaving'); leaving = leavingScene = null; };

  const show = (ni, nb, { animate = true } = {}) => {
    ni = Math.max(0, Math.min(scene.length - 1, ni));
    nb = Math.max(1, Math.min(beats(scene[ni]), nb));
    if (ni !== i) {
      closeLeaving();
      const old = scene[i];
      if (animate && !reduced()) {
        leavingScene = old; old.classList.add('leaving');
        leaving = old.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 320, easing: 'cubic-bezier(0.55,0,0.9,0.35)' });
        leaving.onfinish = () => { old.classList.remove('current', 'leaving'); leaving = leavingScene = null; };
      } else old.classList.remove('current');
    }
    i = ni; b = nb;
    const s = scene[i];
    s.classList.add('current');
    s.querySelectorAll('[data-beat]').forEach(e => e.classList.toggle('later', +e.dataset.beat > b));
    status.textContent = `${i + 1} / ${scene.length}`;
    notes.textContent = s.querySelector('aside.note')?.textContent.trim() || '';
    history.replaceState(null, '', `#${s.id}-${b}`);
  };
  // "next" during a transition speeds it up instead of breaking it
  const next = () => { if (leaving) { leaving.playbackRate = 3.5; } b < beats(scene[i]) ? show(i, b + 1) : show(i + 1, 1); };
  const back = () => b > 1 ? show(i, b - 1) : show(i - 1, beats(scene[Math.max(0, i - 1)]));
  const enter = (ni = 0, nb = 1) => { html.classList.add('presenting'); show(ni, nb, { animate: false }); };
  const exit = () => { closeLeaving(); html.classList.remove('presenting', 'with-notes'); scene.forEach(s => s.classList.remove('current')); history.replaceState(null, '', location.pathname + location.search); scene[i].scrollIntoView(); };

  document.querySelector('.present-start').addEventListener('click', () => enter(0, 1));
  document.querySelector('.deck-bar').addEventListener('click', e => {
    const a = e.target.closest('[data-deck]')?.dataset.deck;
    if (a === 'next') next(); if (a === 'back') back();
    if (a === 'notes') html.classList.toggle('with-notes'); if (a === 'exit') exit();
  });
  addEventListener('keydown', e => {
    if (!html.classList.contains('presenting')) return;
    if (['ArrowRight', 'ArrowDown', ' ', 'PageDown', 'Enter'].includes(e.key)) { e.preventDefault(); next(); }
    if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(e.key)) { e.preventDefault(); back(); }
    if (e.key === 'n') html.classList.toggle('with-notes');
    if (e.key === 'Escape') exit();
  });
  // touch: right half goes forward, left half goes back (outside links and buttons)
  addEventListener('click', e => {
    if (!html.classList.contains('presenting') || e.target.closest('a,button,input,select,details,.deck-notes')) return;
    e.clientX > innerWidth / 2 ? next() : back();
  });
  // deep link to a scene and beat: #test-2
  const fromHash = () => { const m = /^#([a-z0-9-]+?)-(\d+)$/.exec(location.hash); const ni = m ? scene.findIndex(s => s.id === m[1]) : -1; if (ni >= 0) enter(ni, +m[2]); };
  addEventListener('hashchange', fromHash); fromHash();
})();
</script>
```

The page URL follows the scene (`#test-2`): a link copied while the presentation is open drops whoever receives it straight into "Present" mode, often on a phone. Before sharing the link, exit the presentation (Esc or ✕), which removes the fragment.

Keys: Right and Down arrows, Space, Enter and Page Down go forward; Left and Up arrows and Page Up go back; N toggles the notes; Esc exits. Touch: the right half goes forward, the left half goes back. The link `#<scene-id>-<beat>` opens the presentation at that point. If a scene contains an animated figure (a guided tour, a dot traveling along the flow), tie its state to the beat: `data-beat` on the figure's elements already works, because the `later` class hides them until their beat comes.

## 4. Directing lessons from "The Last Boring Slide"

- **The unit of direction is the beat, not the slide.** Each scene has several beats; the choreography is a function of the beat (and of its progress), so going back rewinds, jumping lands in the right state, and any exact state can be captured as a screenshot.
- **The frame appears only when the presenter asks for it.** By default you see the scene; counter, notes and controls sit in a discreet bar. In the talk the cursor disappears after two seconds without movement, and the slide grid opens with O.
- **Transitions don't get cut off.** Pressing "next" during a transition speeds it up (3.5 times faster in the talk) instead of truncating it; the engine in section 3 does the same with `playbackRate`.
- **A recurring motif, and an indicator that carries the message.** In the talk, PowerPoint's selection box comes back in five scenes, and the page number climbs along the Fibonacci sequence all the way to infinity, telling the story of exponential growth without words. In a regular page: a progress indicator that says something about the content (hours freed piling up, steps of the process), not just "3 of 8".
- **Lower expectations, then break them.** The talk opens with the flattest corporate template (Arial, gray, bullet points) and has it "fix itself": the contrast makes the first real scene feel enormous. Much less is enough: a deliberately plain first screen and a single break.
- **Callbacks and a recap built from objects already seen.** Each scene leaves a snapshot that comes back later (as a watermark, and in the final recap made by stacking the actual slides). In the plain version: one visual element that reappears, and a recap made of scene thumbnails instead of a list.
- **A fixed typographic anchor.** The sentences almost always sit on the same left margin and in the upper band, while the background changes completely: the eye knows where to read. Text goes where the image is calm; no scrim behind the sentences.
- **Effects go on the background, never on the text.** Grain, vignetting and glows sit on a separate layer; the text is drawn afterwards and stays clean.
- **Autoplay from the same timings.** If each beat has a duration and a pause, the same presentation can run on its own as a preview.
- **Preload the next beat and release the distant ones**, if a scene is heavy (canvas, video).

## 5. What not to copy

- **Text drawn in WebGL or in a canvas**: it can't be selected, searched or translated, and screen readers can't read it. Text stays HTML.
- **A fixed 16:9 scale**: on a phone the talk scales everything down to about a fifth, with titles dropping to 23 px and sources to 6 px. Reading mode needs a fluid layout.
- **No reduced motion, no theme, and no alternative content** without WebGL.
- **The weight**: 5 MB between embedded three.js, nine base64 fonts and images; a long preload before the first frame; the GPU always busy.
- **Scenes made of 35-86 KB of minified shaders**: they can't be edited, reused or verified in a headless browser.
- **Audio that starts on its own**: in an artifact sent to a client, if audio is needed, it starts muted.
- **Presenter-only navigation** (click anywhere to advance, controls discovered by pressing "?"): wrong for someone reading alone, which is why scroll reading stays the base here.
