# Build and QA

A distinctive plan is wasted if the implementation is brittle, inaccessible, or drifts from the plan. This file covers how to structure the CSS so the plan survives, the accessibility and responsive checks that define the quality floor, framework notes, and the critique protocol.

## Contents

1. Architecture: tokens, layers, and specificity
2. Semantic HTML
3. Accessibility checklist
4. Responsive checklist
5. Performance budget
6. Framework notes: plain CSS, React, Tailwind, component libraries
7. Dark mode and theming implementation
8. Single-file and constrained builds
9. The critique protocol
10. Final pre-handoff checklist

## 1. Architecture: tokens, layers, and specificity

Put every design decision into custom properties on `:root`: the palette (world names and role names), type scale, spacing scale, radii, depth, and motion timings. Components refer to role tokens (`var(--color-accent)`), never to raw values. This keeps the plan auditable (change one value, the whole interface follows) and makes later passes cheap. `assets/tokens-starter.css` provides a scaffold.

Use cascade layers to make precedence explicit and eliminate specificity fights:

```css
@layer reset, tokens, base, layout, components, utilities;
```

Within layers, keep specificity flat. Use single-class selectors (`.card`, `.card__title`), avoid mixing element selectors and class selectors that target the same property, avoid `!important` outside the reduced-motion safety net and utilities, and avoid IDs for styling. Order of declaration then decides ties, and you can reason about it.

The silent bug to guard against is two rules that both set padding or margin on the same element and cancel each other, typically a `.section` rule and a component rule. Resolve it structurally: let one layout class own vertical rhythm between sections (`.section { padding-block: var(--space-section); }`), and let components own only their own internal spacing. Never set outer margin on a component; let its parent's `gap` place it.

Use logical properties (`margin-inline`, `padding-block`, `inset-inline-start`) so right-to-left and vertical writing modes work. Use `gap` over margins for sibling spacing. Use `min()`, `max()`, and `clamp()` for fluid sizes. Use `aspect-ratio` for media. Use container queries for components. Name classes by role, not appearance (`.notice`, not `.red-box`).

## 2. Semantic HTML

Use landmarks (`header`, `nav`, `main`, `footer`, `aside`, and `section` with a heading) so assistive technology users can navigate. Use exactly one `h1`, and do not skip heading levels; choose heading level for structure and style it with a class for appearance. Use `button` for actions and `a` for navigation, `ul`/`ol` for lists, `table` with `th scope` for data, `figure` and `figcaption` for captioned media, `time` with `datetime` for dates, and `label` tied to every form control. Set `lang` on `html` and on any passage in a different language. Include `<meta name="viewport" content="width=device-width, initial-scale=1">`. Provide a skip link as the first focusable element on multi-section pages.

## 3. Accessibility checklist

Contrast meets 4.5:1 for body text and 3:1 for large text and UI boundaries, in every state and every theme. Focus is visible on every interactive element via `:focus-visible`, with a ring of at least 2px at 3:1 contrast, and the tab order follows the visual order. Everything that can be done with a pointer can be done with a keyboard. Touch targets are at least 44 by 44 CSS pixels. Meaningful images have descriptive `alt`; decorative images have `alt=""`; icons that act as buttons have an accessible name. Form controls have visible labels; errors are associated with fields (`aria-describedby`) and announced (`aria-live` or focus management). Color is never the only carrier of information. Motion respects `prefers-reduced-motion`, and nothing flashes more than three times per second. Text can be resized to 200 percent and zoomed to 400 percent without loss of content or two-dimensional scrolling (except for data tables and maps). Page title is meaningful and unique. Dialogs trap focus, restore it on close, and close on Escape. Links have distinguishable text, not "click here". Use ARIA only when native HTML cannot do the job, and use it correctly.

## 4. Responsive checklist

Check at 360, 600, 820, 1024, 1280, and 1600 pixels wide, plus landscape phone and 200 percent zoom. Confirm there is no horizontal scroll except in deliberate scroll containers. Confirm the longest realistic strings do not break layouts (long names, long German compounds, large numbers, empty states, and very short content). Confirm images do not shift layout as they load. Confirm fixed and sticky elements do not consume a large part of a short viewport. Confirm tap targets are comfortable and not adjacent to destructive actions without space. Confirm that hover-only features have a touch equivalent. Confirm that tables, charts, and wide code blocks scroll within their own container or restructure. Test with the on-screen keyboard open on a form. Respect safe-area insets on notched devices (`env(safe-area-inset-*)`) where content runs edge to edge.

## 5. Performance budget

Aim for a largest contentful paint under 2.5 seconds on a mid-range phone on a throttled connection, cumulative layout shift under 0.1, and interaction latency under 200ms. Practically: limit fonts to two families and three weights each (or one variable file), subset and preload the above-the-fold faces, use `font-display: swap` or `optional`, provide size-adjusted fallbacks, compress and size images responsively with modern formats and `loading="lazy"` below the fold (but not on the hero image), inline critical CSS for static pages, avoid shipping a large animation library for one effect, and keep JavaScript out of the critical path. Prefer CSS and platform features (`details`/`summary`, `dialog`, `popover`, CSS scroll snap, view transitions) over libraries.

## 6. Framework notes

**Plain HTML and CSS.** Use the token scaffold and layers directly. One stylesheet is often enough.

**React, Vue, Svelte.** Keep design tokens in CSS, not in JavaScript objects, so theming, media queries, and container queries work without re-rendering. Co-locate component styles (CSS modules, scoped styles) but import tokens globally. Do not inline style objects for anything that needs states, media queries, or pseudo-classes. Keep components small, and have them accept variants through props mapped to classes instead of ad-hoc style overrides.

**Tailwind.** Do not accept the default theme. Replace or extend `theme.colors`, `fontFamily`, `fontSize`, `spacing`, and `borderRadius` with the plan's tokens (`theme.extend` with CSS variables is cleanest, so tokens stay single-sourced). Remove the default palette if you do not use it, because stock `slate`, `zinc`, and `indigo` are an instant tell. Resist chaining twenty utilities on one element; extract components. Use arbitrary values sparingly and prefer tokens.

**Component libraries (shadcn/ui, Radix, Material, and similar).** They provide solid accessibility and behavior; restyle them deeply rather than shipping defaults. Override the theme tokens, radii, shadows, and typography first, then adjust the individual components, and delete components you do not need. Default library styling is a major source of sameness.

**Charts (D3, Chart.js, Recharts, Plotly).** Restyle fully: fonts, colors from the palette, gridlines minimal, direct labels, no default legend placement and no default animation unless it carries meaning.

## 7. Dark mode and theming implementation

Define the light tokens on `:root`, override under `@media (prefers-color-scheme: dark)` for `:root:not([data-theme="light"])`, and again under `:root[data-theme="dark"]` so users can choose. Set `color-scheme: light dark` so form controls and scrollbars adapt. Use `light-dark()` for one-line token definitions where support allows. Do not store user choice in a way that causes a flash on load; set the theme attribute in an inline script in the `head` before first paint. Swap or filter images when they have baked-in light backgrounds. Re-verify all contrast pairs in each theme.

## 8. Single-file and constrained builds

When the output must be one file (a chat artifact, an email, a demo), inline the CSS in a `style` element, keep scripts minimal, and use system font stacks with character (see `typography.md`). Where only certain script hosts or font hosts are permitted, check the list first and pin versions of any library you load. Avoid depending on features that need a server. Embed small images as data URIs and keep the file small. Use `localStorage` only where the environment permits it and always wrap it in try/catch.

## 9. The critique protocol

After building, step back and review in this order.

First, the squint test: blur your eyes or view a small screenshot and confirm the eye lands first on the one bold element, then follows a clear path. If several elements compete, quiet the ones that do not matter.

Second, the headline read: read only the headings and the primary buttons from top to bottom. They should tell the story and make sense on their own.

Third, the plan comparison: open the design plan and check each axis against the build. Note any drift and decide whether it is an improvement (update the plan) or an accident (fix the build).

Fourth, the swap test again, now on the built result: if you replaced the subject with an unrelated one, would the page still hold together? If yes, something generic survived.

Fifth, run `python scripts/audit.py` and `python scripts/contrast.py` and resolve or consciously accept each finding.

Sixth, the edge tests: longest content, shortest content, empty states, error states, slow network, keyboard-only navigation, 200 percent zoom, reduced motion, dark mode if offered.

Finally, remove one accessory. Find the decoration, effect, or flourish that serves the brief least and cut it. Then write the design notes.

## 10. Final pre-handoff checklist

The design plan exists and the build matches it, or the drift is deliberate and noted. There is exactly one memorable move and it is not competing with anything. Every color pair has been verified. Type is loaded with fallbacks and no layout shift. The page works at 360 pixels and at 1600 pixels. Keyboard navigation works end to end with visible focus. Reduced motion is respected. No placeholder copy such as "Lorem ipsum" or "Feature one" remains, and anything invented is flagged as placeholder in the hand-off. The audit script's remaining findings are conscious decisions. The hand-off explains the concept, the memorable move, the defaults avoided, the assumptions, and what to test next.
