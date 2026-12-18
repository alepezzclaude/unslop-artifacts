# Motion and interaction

Read this before adding any animation or control. The still page must already be finished: motion is the last pass, and it won't rescue a weak structure.

## Contents

1. When to use motion and when not to
2. Six rules learned from rejected pages
3. What you want to show, and which technique to use
4. Allowed libraries, with verified URLs
5. Recipes (copy and adapt)
6. Checks before publishing

## 1. When to use motion and when not to

Motion comes in only if it does one of these jobs, and the job has to be stated in the page plan:

- **Sequence**: a process that moves forward one step at a time (the email arrives, gets sorted, becomes a draft).
- **Cause and effect**: change a value and see what else changes (more quotes a month, more hours saved).
- **Change of state**: before and after, today and proposed, with and without.
- **Direction**: where a piece of data comes from and where it goes (a signal traveling along the flow).
- **Accumulation**: a quantity taking shape (40 quotes stacking up, a counter that counts up once).
- **The signature moment**: only one per page, at the opening, when the page has to make an impact (a proposal, a pitch, the presentation of a concept). A generative field, a WebGL scene, a title that assembles itself.

Interaction comes in when the reader has to explore on their own:

- **"What if...?"**: a slider or a field that recalculates (volumes, prices, thresholds).
- **Detail on demand**: the "?" attached to a flow step that explains why, long lists inside `<details>`.
- **Comparison**: a today/proposed toggle, one language or the other, one case or the other.
- **Step by step**: forward and back through a diagram, when all the steps together are too much to read.

These don't move: text meant to be read, tables, whole sections with the same fade-up, looping icons that mean nothing.

## 2. Six rules learned from rejected pages

Reviewers reject video that stutters, scroll effects that break when scrolling back or never show up on phones, and heavy GIFs. Many readers open artifacts on a phone. Hence:

1. **Complete at rest.** The first frame contains everything meant to be read, and no element is hidden waiting for the reader to scroll to it. A step-by-step diagram opens with all the steps visible and a button for the guided tour; a counter already holds the final number in the HTML; an entrance starts when the element is about to arrive and brings it to the state it already had (recipe 5.1).
2. **Works with a finger.** Every hover has a touch equivalent (tap opens, tap outside closes). No scroll-jacking, no pinned sections longer than two screens. Test at 390 px.
3. **Light.** What can be done in CSS or SVG is not done with a video or a GIF. Canvas and WebGL stay in a single region, stop when they leave the screen, and have a static version.
4. **State depends on position, not on history.** In scrollytelling, the figure shows the state of the step that is at the center of the screen right now, computed every time. Effects that pile up event after event break when the reader scrolls back up halfway.
5. **Reduced motion means the final state.** With `prefers-reduced-motion: reduce`, nothing moves through space: the reader sees the finished composition, and color and state changes remain.
6. **One strong moment, everything else quiet.** Short durations, a decisive ease-out, no bounce.

### Animator's curves and timings, not presets

AI-made motion has a recognizable signature: everything enters by rising about 24 px with the same curve over 0.6 s, staggered by 0.08 s, and then sits still (these are literally the default presets of HyperFrames' adapters, as Hugh Minh Phan pointed out). The rules that avoid it come from the `motion-designer` skill in motion-kit (https://github.com/hughminhphan/motion-kit, MIT, by Hugh Minh Phan):

- **A curve chosen for the movement**, not a default: an arrival, a heavy object and a state snap each get a different curve.
- **Duration from distance and weight**: a small move is quick, a large panel is slow. As a guide, (9 + 1.15·√pixels) frames at 60 fps, times 0.7 if light and 1.35 if heavy.
- **One element leads, the others react at irregular offsets** (0, 70, 150, 250, 370, 500 ms), never a uniform stagger.
- **Exits last about two thirds as long as entrances** and accelerate.
- **Supporting text simply appears**; only text that is actually typed in real life gets typed out letter by letter (a prompt, an email being written). Rising masks and blur-ins are the most overused moves: last on the list.

Tokens to put in `:root` (they are plain `cubic-bezier` values, valid in CSS, the Web Animations API and GSAP, via `CustomEase` or as a string):

```css
:root {
  --c-land:   cubic-bezier(0.1, 0.75, 0.15, 1);   /* kit.land: arrives fast and settles slowly; entrances */
  --c-heavy:  cubic-bezier(0.75, 0, 0.18, 1);     /* kit.heavy: starts slow, lands firmly; panels, cameras */
  --c-whip:   cubic-bezier(0.85, 0, 0.15, 1);     /* kit.whip: still, snap, still; state changes */
  --c-reveal: cubic-bezier(0.22, 1, 0.36, 1);     /* kit.reveal: almost all of it in the first third; reveals */
  --c-leave:  cubic-bezier(0.55, 0, 0.9, 0.35);   /* kit.leave: accelerates and goes; exits */
  --c-drift:  cubic-bezier(0.4, 0, 0.6, 1);       /* kit.drift: slow continuous motion */
  --ease-out: var(--c-reveal); --ease-expo: cubic-bezier(0.16, 1, 0.3, 1); --ease-in-out: var(--c-heavy);
  --t-ui: 240ms; --t-reveal: 800ms; --t-open: 1200ms;
}
```

Pick the page's register once: an explainer for a client is *editorial* (clear cause and effect, `--c-land`, `--c-heavy`, `--c-reveal`, pauses that breathe); a technical report is *precise* (short, few movements, `--c-whip` for states); a proposal or a pitch can have a single *expressive* moment at the opening. Reference durations: feedback 100-160 ms, state changes 200-300 ms, reveals 600-900 ms, a line drawing itself 1-1.6 s.

## 3. What you want to show, and which technique to use

| What | Technique | Library |
|---|---|---|
| A process with 3-8 steps | SVG diagram with a guided tour (recipe 5.2) | none |
| The direction of a data flow | A dot that travels along the connection (5.3) | none (SMIL) or GSAP MotionPath |
| A line or path that takes shape | `stroke-dashoffset` on entrance (5.4) | none or GSAP DrawSVG |
| A long story with a figure that changes | Scrollytelling: sticky figure and steps (5.5) | none or scrollama |
| A number that counts | Counter that runs once, with the final value already in the HTML (5.6) | none |
| "What if...?" on volumes, prices, times | Slider with a pure calculation function (5.7) | none |
| The reason behind a step | "?" attached to the diagram node (5.8) | none |
| Today versus proposed | Toggle that changes the state of the same figure (5.9) | none |
| Flows with quantities (from where to where, how many) | Sankey | d3 + d3-sankey |
| Networks, hierarchies, maps, treemaps | Computed layouts | d3 |
| A standard chart, done fast | Declarative chart | Observable Plot (but follow the `dataviz` skill, if available) |
| Hand-drawn look (sketch, whiteboard) | Rough shapes | rough.js |
| Choreographed sequences, text entering line by line | Timeline | GSAP (+ SplitText, ScrollTrigger) |
| Atmosphere, generative field, visual metaphor | Generative 2D canvas (5.10) | p5.js |
| Shaders, light, material (twigl style) | Full-screen fragment shader (5.11) | none or twgl.js |
| A real 3D object or space | 3D scene (5.12) | three.js |

For data charts (bars, lines, pies, heatmaps), load Claude's built-in `dataviz` skill if available and follow its procedure: form, color, validator, hover.

## 4. Allowed libraries, with verified URLs

The artifact CSP accepts scripts only from cdnjs, jsdelivr/npm, unpkg, Tailwind Play and jQuery, with an exact version published at least two weeks earlier. Library stylesheets have to be pasted inline; `fetch` to other sites is blocked (data lives in the page or in files published next to it). URLs checked on 2026-12-03 (HTTP 200):

| Library | Script | Notes |
|---|---|---|
| GSAP 3.15.1 | `https://cdnjs.cloudflare.com/ajax/libs/gsap/3.15.1/gsap.min.js` | Free plugins in the same folder: `ScrollTrigger.min.js`, `SplitText.min.js`, `MotionPathPlugin.min.js`, `DrawSVGPlugin.min.js`. Register them with `gsap.registerPlugin(...)` |
| d3 7.9.0 | `https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js` | Global `d3` |
| d3-sankey 0.12.3 | `https://cdn.jsdelivr.net/npm/d3-sankey@0.12.3/dist/d3-sankey.min.js` | After d3; exposes `d3.sankey` |
| Observable Plot 0.6.17 | `https://cdn.jsdelivr.net/npm/@observablehq/plot@0.6.17/dist/plot.umd.min.js` | After d3; global `Plot` |
| p5.js 1.11.3 | `https://cdnjs.cloudflare.com/ajax/libs/p5.js/1.11.3/p5.min.js` | Always use instance mode (5.10). The 2.x series changes the API: stay on 1.11 |
| three.js 0.170.0 | `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js` | ES modules only, with an import map (5.12). Add-ons in `examples/jsm/` |
| twgl.js 7.0.0 | `https://cdnjs.cloudflare.com/ajax/libs/twgl.js/7.0.0/twgl.min.js` | Optional: the 5.11 runner doesn't need it |
| rough.js 4.6.6 | `https://cdn.jsdelivr.net/npm/roughjs@4.6.6/bundled/rough.js` | Global `rough` |
| scrollama 3.2.0 | `https://cdnjs.cloudflare.com/ajax/libs/scrollama/3.2.0/scrollama.min.js` | Optional: recipe 5.5 does the same with IntersectionObserver |

Before adding a library, ask whether it does substantial work. Reveals, counters, sliders, tooltips, guided tours and traveling dots take a few lines and nothing else.

## 5. Recipes

### 5.1 The shared base (required by all the others)

The recipes that follow use `reduced`, `fmt` and `whenNear`, defined here. Put this block in once, before the other scripts.

The principle: **no element is hidden while waiting for the scroll.** At rest everything is visible and complete (the preview, a full-page capture, readers who don't scroll). The animation starts shortly before the element enters the screen (positive `rootMargin`) and runs once, with the Web Animations API, from its starting state to the final state that was already there.

```html
<script>
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fmt = (v, d = 0) => new Intl.NumberFormat(undefined, { minimumFractionDigits: d, maximumFractionDigits: d }).format(v);
  // runs fn(el) once, as soon as el is about to enter the screen; does nothing with reduced motion
  const whenNear = (selector, fn) => {
    if (reduced) return;
    const obs = new IntersectionObserver((entries) => entries.forEach(en => {
      if (en.isIntersecting) { obs.unobserve(en.target); fn(en.target); }
    }), { rootMargin: '0px 0px 12% 0px' });
    document.querySelectorAll(selector).forEach(el => obs.observe(el));
  };
  // group entrance: one element leads, the others react at irregular offsets, starting from the visible state
  const OFFSETS = [0, 70, 150, 250, 370, 500];
  whenNear('[data-enter]', group => {
    [...group.children].forEach((el, i) => el.animate(
      [{ opacity: 0, translate: '0 14px' }, { opacity: 1, translate: '0 0' }],
      { duration: 700, delay: OFFSETS[Math.min(i, OFFSETS.length - 1)], easing: 'cubic-bezier(0.1, 0.75, 0.15, 1)', fill: 'backwards' }
    ));
  });
</script>
```

Put `data-enter` on the container of a few elements that arrive in reading order (title, figure, caption), not on every section. `fill: 'backwards'` holds the element in its initial state only during the delay; then the animation brings it to the state it already had.

### 5.2 Diagram with a guided tour

The diagram opens complete. "Step through" lights up one step at a time, dims the ones after it and shows that step's explanation alongside. It works with a mouse, a finger and the keyboard.

```html
<figure class="tour" data-tour>
  <svg viewBox="0 0 760 200" role="img" aria-label="The path of an email: it arrives, gets read, becomes a draft, a person sends it">
    <g data-step="1">...node and arrow for step 1...</g>
    <g data-step="2">...</g>
    <g data-step="3">...</g>
  </svg>
  <ol class="tour-steps">
    <li data-step="1"><strong>The email lands in Harbor Travel's info@ inbox.</strong> Every two minutes the system checks for new ones.</li>
    <li data-step="2">...</li>
    <li data-step="3">...</li>
  </ol>
  <div class="tour-controls">
    <button type="button" data-action="back">Back</button>
    <span aria-live="polite" data-status></span>
    <button type="button" data-action="next">Step through</button>
    <button type="button" data-action="all">Show all</button>
  </div>
</figure>
<style>
  .tour [data-step] { transition: opacity var(--t-ui) var(--ease-out); }
  .tour [data-step].dim { opacity: .18; }
  .tour li[data-step].dim { display: none; }        /* text for future steps disappears, text for past steps stays */
  .tour [data-step].current { color: var(--accent); }
  .tour g[data-step].current { stroke: var(--accent); }
</style>
<script>
  document.querySelectorAll('[data-tour]').forEach(fig => {
    const n = Math.max(...[...fig.querySelectorAll('[data-step]')].map(el => +el.dataset.step));
    const status = fig.querySelector('[data-status]');
    const next = fig.querySelector('[data-action="next"]');
    let k = 0; // 0 = everything visible
    const show = (target) => {
      k = Math.max(0, Math.min(n, target));
      fig.querySelectorAll('[data-step]').forEach(el => {
        const p = +el.dataset.step;
        el.classList.toggle('dim', k > 0 && p > k);
        el.classList.toggle('current', k > 0 && p === k);
      });
      status.textContent = k ? `Step ${k} of ${n}` : '';
      next.textContent = k === 0 ? 'Step through' : k === n ? 'Start over' : 'Next';
    };
    fig.addEventListener('click', e => {
      const a = e.target.closest('[data-action]')?.dataset.action;
      if (a === 'next') show(k === n ? 1 : k + 1);
      if (a === 'back') show(k <= 1 ? 1 : k - 1);
      if (a === 'all') show(0);
    });
    fig.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') show(k + 1);
      if (e.key === 'ArrowLeft') show(k - 1);
    });
    show(0);
  });
</script>
```

### 5.3 A dot that travels along the connection

It shows the direction of the flow. SMIL follows the drawn path exactly and needs no library; the dot stops when off screen and with reduced motion.

```html
<svg viewBox="0 0 600 160" class="flow" role="img" aria-label="Data goes from the form to the CRM and then to the report">
  <path id="path-1" d="M40 80 C 180 80, 220 30, 300 30 S 440 80, 560 80" fill="none" stroke="currentColor" stroke-width="2"/>
  <circle r="6" fill="var(--accent)">
    <animateMotion dur="2.8s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.76 0 0.24 1">
      <mpath href="#path-1"/>
    </animateMotion>
  </circle>
</svg>
<script>
  document.querySelectorAll('svg.flow').forEach(svg => {
    if (reduced) { // no motion: the dot rests at the end of the path
      svg.querySelectorAll('animateMotion').forEach(a => {
        const path = svg.querySelector(a.querySelector('mpath').getAttribute('href'));
        const end = path.getPointAtLength(path.getTotalLength());
        a.parentElement.setAttribute('cx', end.x); a.parentElement.setAttribute('cy', end.y); a.remove();
      });
      return;
    }
    new IntersectionObserver(([en]) => en.isIntersecting ? svg.unpauseAnimations() : svg.pauseAnimations()).observe(svg);
  });
</script>
```

One dot per important connection, not one on every arrow. With GSAP: `gsap.to(el, { motionPath: { path: '#path-1', align: '#path-1', alignOrigin: [0.5, 0.5] }, duration: 2.8, repeat: -1, ease: 'power2.inOut' })`.

### 5.4 A line that draws itself

At rest the line is already drawn; when it is about to enter the screen, it redraws itself once.

```html
<svg class="draw" viewBox="0 0 600 160">...<path d="..." fill="none" stroke="currentColor"/>...</svg>
<script>
  whenNear('.draw', svg => svg.querySelectorAll('path').forEach((p, i) => {
    const l = Math.ceil(p.getTotalLength());
    p.style.strokeDasharray = l;
    p.animate([{ strokeDashoffset: l }, { strokeDashoffset: 0 }],
      { duration: 1300, delay: i * 120, easing: 'cubic-bezier(0.16, 1, 0.3, 1)', fill: 'backwards' })
      .finished.then(() => p.style.strokeDasharray = '');
  }));
</script>
```

### 5.5 Scrollytelling that doesn't jam

The figure stays pinned at the top while the steps scroll past, and shows the state of the step crossing the middle band of the screen. The state is an attribute and the CSS draws each state: no effect piles up, so scrolling back up halfway works. On phones the figure sits at the top and takes up at most 42% of the screen.

```html
<section class="story">
  <figure class="story-figure" data-state="1">...SVG with elements that the CSS shows per state...</figure>
  <div class="story-steps">
    <p data-step="1"><strong>At Harbor Travel today, Tom reads every email.</strong> ...</p>
    <p data-step="2">...</p>
    <p data-step="3">...</p>
  </div>
</section>
<style>
  .story { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); gap: 3rem; }
  .story-figure { position: sticky; top: calc(env(safe-area-inset-top, 0px) + 2rem); align-self: start; }
  .story-steps p { min-height: 70svh; display: flex; flex-direction: column; justify-content: center; }
  .story-steps p:last-child { min-height: 50svh; }
  @media (max-width: 760px) {
    .story { grid-template-columns: minmax(0, 1fr); }
    .story-figure { max-height: 42svh; z-index: 1; background: var(--bg); }
    .story-steps p { min-height: 60svh; }
  }
  /* example state: node 3 lights up from step 3 onward */
  .story-figure .n3 { opacity: .2; transition: opacity var(--t-ui) var(--ease-out); }
  .story-figure[data-state="3"] .n3 { opacity: 1; }
</style>
<script>
  document.querySelectorAll('.story').forEach(st => {
    const fig = st.querySelector('.story-figure');
    const obs = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) fig.dataset.state = en.target.dataset.step;
    }), { rootMargin: '-45% 0px -45% 0px' }); // only the middle band
    st.querySelectorAll('[data-step]').forEach(p => obs.observe(p));
  });
</script>
```

Without JavaScript the figure stays in state 1 and all the text can be read: that's why state 1 has to be a figure that makes sense on its own. If the final figure (all nodes lit) is the one that sums everything up, also place it, static, after the last step.

### 5.6 A counter that counts up once

The final number is already in the HTML, so the preview, a phone without scripts and reduced motion all see it.

```html
<span class="count" data-value="1340" data-decimals="0">1,340</span>
<script>
  whenNear('.count', el => {
    const end = +el.dataset.value, d = +(el.dataset.decimals || 0), t0 = performance.now();
    const step = t => { const k = Math.min(1, (t - t0) / 900); el.textContent = fmt(end * (1 - (1 - k) ** 4), d); if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  });
</script>
```

### 5.7 "What if...?" with a slider

The calculation is a pure function, tested once against a known value before publishing. The page opens with the client's real values, not with the slider at zero.

```html
<div class="sim">
  <label for="quotes">Quotes per month <output for="quotes" id="quotes-v">40</output></label>
  <input id="quotes" type="range" min="10" max="120" step="5" value="40">
  <p id="sim-result"></p>
  <svg viewBox="0 0 600 90" role="img" aria-label="Hours per month today and with the agent">
    <rect id="bar-today" x="0" y="10" height="28" rx="4" fill="var(--muted)"/>
    <rect id="bar-after" x="0" y="52" height="28" rx="4" fill="var(--accent)"/>
  </svg>
</div>
<script>
  const compute = n => ({ today: n * 190 / 60, after: n * 25 / 60 }); // minutes per quote -> hours per month
  const s = document.getElementById('quotes');
  const render = () => {
    const n = +s.value, r = compute(n), max = compute(+s.max).today;
    document.getElementById('quotes-v').value = n;
    document.getElementById('bar-today').setAttribute('width', 600 * r.today / max);
    document.getElementById('bar-after').setAttribute('width', 600 * r.after / max);
    document.getElementById('sim-result').textContent =
      `With ${n} quotes a month, Oakline Windows' estimating team goes from ${fmt(r.today, 0)} to ${fmt(r.after, 0)} hours of work: ${fmt(r.today - r.after, 0)} hours freed up.`;
  };
  s.addEventListener('input', render); render();
</script>
```

The sentence that updates is the most important part: the reader reads the consequence, not just a bar that gets longer.

### 5.8 The "?" attached to a step

HTML buttons over the SVG, positioned as percentages of the `viewBox` coordinates, so they follow the diagram at every width. `<details>` opens on tap and from the keyboard without JavaScript; with a mouse it also opens on hover.

```html
<div class="with-why" style="position: relative">
  <svg viewBox="0 0 760 240">...</svg>
  <details class="why" style="left: calc(412 / 760 * 100%); top: calc(64 / 240 * 100%)">
    <summary aria-label="Why we wait 20 minutes">?</summary>
    <p>We wait 20 minutes because the salesperson sometimes calls right back: this way the task doesn't close before the call is over.</p>
  </details>
</div>
<style>
  .why { position: absolute; translate: -50% -50%; }
  .why summary { list-style: none; width: 28px; height: 28px; border-radius: 50%; display: grid; place-items: center;
    background: var(--accent); color: var(--on-accent); font-weight: 700; cursor: pointer; }
  .why summary::-webkit-details-marker { display: none; }
  .why p { position: absolute; z-index: 5; top: 34px; left: 50%; translate: -50% 0; width: min(280px, 80vw);
    background: var(--surface); color: var(--fg); padding: .75rem .9rem; border-radius: 8px; box-shadow: 0 6px 24px rgb(0 0 0 / .18); }
</style>
<script>
  const whys = [...document.querySelectorAll('.why')];
  // only one "?" open at a time; a tap or click outside closes it
  whys.forEach(d => d.addEventListener('toggle', () => { if (d.open) whys.forEach(x => x !== d && (x.open = false)); }));
  document.addEventListener('click', e => whys.forEach(d => { if (!d.contains(e.target)) d.open = false; }));
  if (matchMedia('(hover: hover)').matches) whys.forEach(d => {
    d.addEventListener('pointerenter', () => d.open = true);
    d.addEventListener('pointerleave', () => d.open = false);
  });
</script>
```

The "?" text is a complete sentence that answers the question the reader would ask while looking at that step. Check on a phone that the popover doesn't run off the screen (if the node is close to the edge, anchor the popover to the left or to the right instead of the center).

### 5.9 Today and proposed on the same figure

A single figure with two states and a toggle above it. The parts that change get the classes `only-today` and `only-proposed`; everything else stays still, so the eye sees exactly the difference.

```html
<div class="compare" data-view="today">
  <div role="group" aria-label="View">
    <button type="button" aria-pressed="true" data-view="today">Today</button>
    <button type="button" aria-pressed="false" data-view="proposed">With the change</button>
  </div>
  <svg viewBox="0 0 760 260">...<g class="only-today">...</g><g class="only-proposed">...</g></svg>
  <p class="only-today">Today every call creates a task that stays open until the end of the day.</p>
  <p class="only-proposed">With the change, the task closes as soon as the call ends.</p>
</div>
<style>
  .compare .only-today, .compare .only-proposed { transition: opacity var(--t-ui) var(--ease-out); }
  .compare[data-view="today"] .only-proposed, .compare[data-view="proposed"] .only-today { opacity: 0; }
  .compare[data-view="today"] p.only-proposed, .compare[data-view="proposed"] p.only-today { display: none; }
</style>
<script>
  document.querySelectorAll('.compare').forEach(c => c.addEventListener('click', e => {
    const b = e.target.closest('button[data-view]'); if (!b) return;
    c.dataset.view = b.dataset.view;
    c.querySelectorAll('button[data-view]').forEach(x => x.setAttribute('aria-pressed', x === b));
  }));
</script>
```

If the comparison is the point of the page, on desktop also show the two versions side by side (static) below the toggle: the preview and anyone who prints the page see both.

### 5.10 Generative field with p5.js

Always in instance mode inside a container, with colors read from the tokens, stopped when off screen, and a single frame with reduced motion. p5 1.x understands neither `oklch()` nor `var()`: `rgbOf` converts any CSS color to `[r, g, b]` by way of a canvas pixel, once and again on every theme change.

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/p5.js/1.11.3/p5.min.js"></script>
<div id="field" class="field" aria-hidden="true"></div>
<script>
  const rgbOf = (() => {
    const cx = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
    return name => {
      cx.clearRect(0, 0, 1, 1);
      cx.fillStyle = getComputedStyle(document.documentElement).getPropertyValue(name).trim() || '#000';
      cx.fillRect(0, 0, 1, 1);
      return [...cx.getImageData(0, 0, 1, 1).data.slice(0, 3)];
    };
  })();
  new p5(p => {
    const box = document.getElementById('field');
    let col = {};
    const readColors = () => { col = { bg: rgbOf('--bg'), accent: rgbOf('--accent') }; p.redraw(); };
    p.setup = () => {
      p.createCanvas(box.clientWidth, box.clientHeight).parent(box);
      p.pixelDensity(Math.min(2, window.devicePixelRatio));
      readColors();
      matchMedia('(prefers-color-scheme: dark)').addEventListener('change', readColors);
      if (reduced) p.noLoop();
      else new IntersectionObserver(([en]) => en.isIntersecting ? p.loop() : p.noLoop()).observe(box);
    };
    p.windowResized = () => p.resizeCanvas(box.clientWidth, box.clientHeight);
    p.draw = () => {
      p.background(...col.bg);
      p.stroke(...col.accent); p.noFill();
      const t = p.frameCount * 0.004;
      for (let y = 20; y < p.height; y += 18) {
        p.beginShape();
        for (let x = 0; x <= p.width; x += 12) p.vertex(x, y + 30 * (p.noise(x * 0.004, y * 0.01, t) - 0.5));
        p.endShape();
      }
    };
  });
</script>
```

The field is semantic decoration: it has to say something about the subject (flow lines for a process, particles that cluster for a classification, a grid that fills up for a schedule). Put text over an animated canvas only if the contrast holds in every frame.

### 5.11 Full-screen shader (twigl style)

For light, material, atmosphere. The runner takes a GLSL function written with twigl's classic-mode uniforms (`r` resolution, `t` time, `m` mouse). Without WebGL, the container's CSS background stays.

```html
<canvas id="glow" class="glow" aria-hidden="true"></canvas>
<script>
  (() => {
    const c = document.getElementById('glow'), gl = c.getContext('webgl');
    if (!gl) return; // the canvas keeps its CSS background
    const frag = `precision highp float; uniform vec2 r; uniform float t; uniform vec2 m;
      void main(){ vec2 p=(gl_FragCoord.xy*2.-r)/min(r.x,r.y); float d=length(p-vec2(sin(t*.3),cos(t*.2))*.4);
      vec3 col=mix(vec3(.05,.07,.09), vec3(1.,.58,0.), smoothstep(.9,.0,d)); gl_FragColor=vec4(col,1.); }`;
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
    const pr = gl.createProgram();
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));
    gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, frag)); gl.linkProgram(pr); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    const U = n => gl.getUniformLocation(pr, n); let mx = 0, my = 0, active = true, raf = 0;
    c.addEventListener('pointermove', e => { const b = c.getBoundingClientRect(); mx = e.clientX - b.left; my = b.height - (e.clientY - b.top); });
    const tick = ms => {
      const dpr = Math.min(2, devicePixelRatio), w = c.clientWidth * dpr, h = c.clientHeight * dpr;
      if (c.width !== w || c.height !== h) { c.width = w; c.height = h; gl.viewport(0, 0, w, h); }
      gl.uniform2f(U('r'), w, h); gl.uniform1f(U('t'), reduced ? 4 : ms / 1000); gl.uniform2f(U('m'), mx * dpr, my * dpr);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
      raf = active && !reduced ? requestAnimationFrame(tick) : 0;
    };
    new IntersectionObserver(([en]) => { active = en.isIntersecting; if (active && !raf) raf = requestAnimationFrame(tick); }).observe(c);
  })();
</script>
```

Keep the shader in a band (the opening, a divider between chapters), not behind text that has to be read.

### 5.12 3D scene with three.js

Only when the three-dimensional space or object is the content (a building, a path through space, a distribution to turn around). ES modules with an import map, everything from the same host.

```html
<script type="importmap">
  { "imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/" } }
</script>
<div id="scene3d" class="scene3d" role="img" aria-label="..."></div>
<script type="module">
  import * as THREE from 'three';
  import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
  const box = document.getElementById('scene3d');
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(2, devicePixelRatio)); renderer.setSize(box.clientWidth, box.clientHeight); box.append(renderer.domElement);
  const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(40, box.clientWidth / box.clientHeight, 0.1, 100);
  camera.position.set(4, 3, 6);
  const controls = new OrbitControls(camera, renderer.domElement); controls.enableZoom = false; // the mouse wheel has to scroll the page
  scene.add(new THREE.HemisphereLight(0xffffff, 0x334455, 2));
  // ... objects ...
  new ResizeObserver(() => { camera.aspect = box.clientWidth / box.clientHeight; camera.updateProjectionMatrix(); renderer.setSize(box.clientWidth, box.clientHeight); }).observe(box);
  let active = true; new IntersectionObserver(([en]) => active = en.isIntersecting).observe(box);
  renderer.setAnimationLoop(() => { if (!active) return; controls.update(); renderer.render(scene, camera); });
</script>
```

On phones, dragging rotates the scene and blocks scrolling: leave free space on the sides for scrolling, or have the scene rotate slowly on its own and turn the controls off below 760 px.

## 6. Checks before publishing

- The page at desktop width and at 390 px, with the browser console open, and once more with reduced motion turned on: no JavaScript errors, no resources that failed to load, no invisible text after loading, no horizontal scroll on the phone.
- The first screen on a phone, and the whole page with reduced motion: the page makes sense when nothing moves.
- Every animation has to pass the question "what would the reader lose if I removed it?". If the answer is "nothing", remove it.
