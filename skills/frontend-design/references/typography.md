# Typography

Type carries the personality of a page more than any other single element. A page with mediocre layout and excellent type reads as designed; the reverse rarely does. This file covers how to choose faces on purpose, how to set them, and how to load them without damaging the experience.

## Contents

1. Choosing by intent, not habit
2. Candidate faces by personality
3. Pairing rules
4. Reflex choices to avoid
5. Scale, size, and rhythm
6. Fluid type
7. Tracking, case, and numerals
8. OpenType and modern CSS
9. Treating headlines as design objects
10. Loading and fallbacks
11. System font stacks with character
12. Non-Latin scripts

## 1. Choosing by intent, not habit

Start from words, not font names. Write three adjectives for the voice the type should have, drawn from the subject vocabulary and the register dials (for example "stenciled, sturdy, unfussy" for a freight tool, or "bookish, warm, slightly irregular" for a ceramics studio). Then ask four structural questions, because they narrow the field faster than taste does.

Is the type meant to be read in long runs or scanned in fragments? Long runs favor text faces with open apertures, moderate contrast, and sturdy serifs or a humanist sans. Fragments tolerate more character.

What does the subject's own notation look like? Stencil, engraving, handwriting, typewriter, signage, and screen-print each point somewhere specific.

How wide and how heavy should the voice be? Condensed and heavy shouts and fits tall, narrow spaces. Wide and light is airy and technical. Mid widths and weights are neutral. Variable fonts with a width axis (Archivo, Roboto Flex, Anybody) let one family span the range.

What is the environment's constraint? If only system fonts or a single CDN are available, decide that first (see section 11).

Use one family or two. If two, make them clearly different in structure, such as a slab with a humanist sans, or a text serif with a grotesque. Two faces that are similar but not identical look like a mistake. A single family with a wide weight and width range, used with discipline, is often the more distinctive choice.

## 2. Candidate faces by personality

These are real, freely available families (almost all on Google Fonts) grouped by the voice they carry. They are starting points to shortlist from; always verify a face has the weights, language coverage, and features you need before committing.

**Bookish and warm text serifs:** Newsreader, Source Serif 4, Literata, Spectral, Crimson Pro, Vollkorn, Gelasio, Petrona, Brygada 1918, Alegreya, STIX Two Text.

**Sturdy and institutional serifs and slabs:** Libre Caslon Text, Bitter, Zilla Slab, Roboto Serif, Besley, Domine, Arvo, Young Serif, Piazzolla.

**Expressive display serifs (use at large sizes only):** Bodoni Moda, Abril Fatface, Gloock, Rozha One, Yeseva One, DM Serif Display, Cormorant (at display sizes), Shrikhand for deliberate retro warmth.

**Humanist and friendly sans:** Public Sans, Source Sans 3, Atkinson Hyperlegible (very legible, a good accessibility signal), Hanken Grotesk, Figtree, Albert Sans, Karla, Commissioner, Onest.

**Neutral grotesques and workhorse sans:** IBM Plex Sans, Work Sans, Instrument Sans, Schibsted Grotesk, Familjen Grotesk, Archivo, Golos Text, Geologica.

**Condensed, industrial, and signage:** Barlow Condensed, Saira Condensed, Big Shoulders Display, Oswald, Antonio, Archivo Narrow, Pathway Gothic One.

**Geometric and rounded (friendly, youthful, toy-like):** Nunito, Quicksand, Fredoka, Baloo 2, Lexend, M PLUS Rounded 1c, Varela Round.

**Quirky and characterful display:** Syne, Unbounded, Bricolage Grotesque, Climate Crisis, Rubik Mono One, Bungee, Titan One, Chango, Righteous.

**Monospace (for code, codes, and data only):** IBM Plex Mono, JetBrains Mono, DM Mono, Martian Mono, Fragment Mono, Spline Sans Mono.

**Hand and script (sparingly, for annotation or signature moments):** Caveat, Kalam, Patrick Hand, Reenie Beanie, Homemade Apple.

**Pixel, terminal, and retro-screen:** Pixelify Sans, Silkscreen, VT323, Press Start 2P.

## 3. Pairing rules

Contrast the structure, not just the style. Serif with sans, slab with grotesque, condensed with extended, geometric with humanist. Match the x-height roughly so that mixed lines do not look uneven. Give each face a distinct job: one for headlines and one for text, or one for narrative and one for data. If you cannot say what each face is for, drop one.

Limit weights. Load at most three weights per family (for example 400, 600, 800) unless it is a variable font. Every extra weight is a performance cost and an invitation to inconsistency.

Let the display face earn its place. Expressive display faces look excellent at 48px and unreadable at 14px. Set them only at sizes where their detail survives, and hand off to a plainer face for anything small.

## 4. Reflex choices to avoid

These are the faces most commonly reached for on every project, which makes them signals of a default rather than a decision. They are not bad faces; they are bad as unexamined first choices.

Body or UI: Inter, Roboto, Open Sans, Poppins, Montserrat. Display or "elegant": Playfair Display, and increasingly Fraunces and Instrument Serif. "Technical" or "startup": Space Grotesk, Manrope, Outfit, DM Sans, Plus Jakarta Sans. "Developer" accents: a monospace face used on every small label regardless of whether the content is code.

Use one of these only when the brief names it, the client's brand already uses it, or you can say why it is the best answer for this specific subject. If you do use one, make the rest of the system distinctive enough that it is not carrying the identity.

## 5. Scale, size, and rhythm

Pick a ratio and use it consistently. A ratio of 1.2 (minor third) suits dense interfaces; 1.25 (major third) suits most pages; 1.333 to 1.5 suits editorial and poster-like designs where large type is the point. Generate steps outward from the body size in both directions, and use only those steps.

Body size: 16 to 19px for interfaces, 18 to 20px for long reading. Never go below 14px for text a person has to read; below 12px only for legal fine print and never for essential information.

Line-height depends on size, measure, and face. Roughly: body sans 1.45 to 1.55; body serif 1.55 to 1.65 (serifs benefit from a little more space); headlines 1.0 to 1.2, tightening as size grows; UI labels and buttons 1.2 to 1.3; long measures want more, short measures less.

Measure (line length): 45 to 72 characters for reading text, with 60 to 66 as the sweet spot. Serifs tolerate slightly longer lines. Set it with `max-width: 65ch` on the text container rather than by pixel width. Short ragged measures (30 to 40 characters) are fine for captions, sidebars, and narrow columns.

Vertical rhythm: pick a base unit (4px or 8px) and keep spacing on multiples. Space above a heading should exceed space below it, so the heading attaches to what it introduces.

## 6. Fluid type

Fluid type scales smoothly between a small and large viewport instead of jumping at breakpoints. The formula for `clamp(min, preferred, max)`:

```
slope      = (maxPx - minPx) / (maxViewportPx - minViewportPx)
intercept  = minPx - slope * minViewportPx
preferred  = intercept (in rem) + slope * 100 (in vw)
```

A worked example for body text growing from 17px at a 360px viewport to 19px at a 1280px viewport: slope is 2 / 920 = 0.002174, so 0.2174vw; intercept is 17 - 0.002174 * 360 = 16.217px, which is 1.0136rem. The result is `clamp(1.0625rem, 1.0136rem + 0.2174vw, 1.1875rem)`.

Large display sizes should scale more aggressively than body. A headline might run from 2.25rem on a phone to 5rem on a wide desktop. Always include `rem` in the preferred value so that user font-size settings still work, and test at 200 percent zoom.

`assets/tokens-starter.css` implements a fluid scale with a ratio you can change in one place.

## 7. Tracking, case, and numerals

Tracking: slightly negative on large display sizes (about -0.01em to -0.03em, depending on the face), neutral on body, slightly positive on small or all-caps text (0.04em to 0.1em). Never track lowercase body text.

All caps: use sparingly and only where the content is genuinely a label, code, or stamp, and always with added tracking. Do not apply tracked all caps as an eyebrow above every heading; that is the single most common generated-page tell.

Numerals: for data, tables, prices, timers, and anything that aligns in columns, use tabular figures (`font-variant-numeric: tabular-nums`). For running text, proportional and oldstyle numerals (`oldstyle-nums`) sit better. Slashed or dotted zero matters in code and IDs.

Punctuation: use true apostrophes and quotation marks, en dashes for ranges, a real minus sign for negatives, a non-breaking space between a number and its unit, and the multiplication sign rather than the letter x. Avoid em dashes as a stylistic tic; one in a hundred sentences is plenty.

## 8. OpenType and modern CSS

`text-wrap: balance` for headlines and short centered text, so lines come out even. `text-wrap: pretty` for body text, which avoids orphans. `font-optical-sizing: auto` when a face has an optical size axis, so large text gets finer detail. `hanging-punctuation: first` where supported, for quotes at the start of a paragraph. `font-kerning: normal` and `text-rendering: optimizeLegibility` are mostly default now, but harmless. `font-variant-caps: all-small-caps` for true small caps only if the font ships them; otherwise the browser fakes them badly. `font-feature-settings` for stylistic sets only when you have inspected the face to see what they do. `font-synthesis: none` to stop the browser faking bold and italic if you have not loaded those styles.

Variable fonts: use their axes deliberately. A weight axis lets you tune headline weight to 650 rather than choosing between 600 and 700. A width axis lets a headline fill its container. An optical size axis improves small and large text at once.

## 9. Treating headlines as design objects

The headline treatment is the most visible typographic decision. Choose one that follows from the subject rather than using the default of a large centered line with one word emphasized. Ideas, each justified by a kind of content:

Extreme scale contrast, with one oversized line and a small, quiet supporting line, for confident statements. Stacked lines with a hanging indent, for editorial or literary subjects. A width-axis headline set to fill the exact column width, for poster-like or signage subjects. Mixed font within a line, used sparingly, where the subject has two voices (a formal name and a hand-lettered qualifier). A headline that is itself data, such as the current number, the current time, the current status, for tools. A headline set vertically or on a baseline grid with the content hanging from it, for rule-book or ledger subjects. A quiet, small headline with generous whitespace, for subjects where restraint is the message (luxury, legal, clinical).

Avoid: emphasizing a single word in italic, bold, or a gradient; gradient-filled text; all-caps tracked eyebrows over every heading; and decorative underlines that carry no meaning.

## 10. Loading and fallbacks

Preconnect to the font host, use `font-display: swap` (or `optional` for non-critical faces), subset to the languages you need, and self-host if you control the build. Load only the weights and styles you use. Preload the one or two files that appear above the fold.

Prevent layout shift by tuning the fallback to match the web font's metrics. Declare a fallback `@font-face` using a local system face and set `size-adjust`, `ascent-override`, `descent-override`, and `line-gap-override` so the swap is invisible. Build-time tools (Fontaine, Capsize, next/font) automate this; if hand-writing, test by throttling the network and watching for jump.

Always provide a complete fallback stack ending in a generic family: `"Newsreader", "Iowan Old Style", "Palatino Linotype", Georgia, serif`.

## 11. System font stacks with character

When no web fonts can load, do not default to one generic `system-ui` stack for everything. Different system stacks carry quite different voices.

Humanist serif (bookish): `Charter, "Bitstream Charter", "Sitka Text", Cambria, serif`

Old-style serif (warm, classic): `"Iowan Old Style", "Palatino Linotype", Palatino, "Book Antiqua", serif`

Transitional serif (sturdy, newsprint): `"Times New Roman", Times, "Liberation Serif", serif` (use at generous sizes and tight tracking so it looks intentional)

Slab (sturdy, industrial): `Rockwell, "Rockwell Nova", "Roboto Slab", "DejaVu Serif", serif`

Neo-grotesque (neutral): `Inter, Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif` (acceptable here because it is a system fallback, not a brand statement)

Geometric (friendly, clean): `Avenir, Montserrat, Corbel, "URW Gothic", sans-serif`

Humanist sans (approachable): `Seravek, "Gill Sans Nova", Ubuntu, Calibri, "DejaVu Sans", sans-serif`

Rounded (soft, playful): `ui-rounded, "Hiragino Maru Gothic ProN", Quicksand, Comfortaa, Manjari, "Arial Rounded MT", "Arial Rounded MT Bold", Calibri, source-sans-pro, sans-serif`

Monospace (data, code): `ui-monospace, "Cascadia Code", "Source Code Pro", Menlo, Consolas, "DejaVu Sans Mono", monospace`

Condensed (signage, labels): `"Arial Narrow", "Roboto Condensed", "Liberation Sans Narrow", sans-serif` at weight 700 and with tracking.

## 12. Non-Latin scripts

If the audience reads Tamil, Hindi, Arabic, Chinese, Japanese, Korean, Thai, Hebrew, or another script, the type decisions change materially and the Latin shortlist above does not apply.

Choose a family designed for that script and pair the Latin face to it so that x-height and weight feel matched. Noto families (Noto Sans Tamil, Noto Serif Tamil, Noto Sans Devanagari, Noto Sans Arabic, Noto Sans JP, Noto Sans KR, Noto Sans SC) cover most scripts reliably; Hind Madurai and Catamaran cover Tamil alongside Latin; Mukta and Hind cover Devanagari with a clean Latin companion; Cairo and IBM Plex Sans Arabic work well for Arabic with Latin.

Many scripts need more line-height than Latin (often 1.6 to 1.8) because of tall ascenders, stacked marks, and conjuncts. Do not apply negative tracking to Indic or Arabic scripts, since it breaks ligatures and joining. Do not use italics for scripts that have no italic tradition; use weight or color instead. Set `lang` on the element so the browser picks the correct glyph variants and hyphenation, use logical CSS properties (`margin-inline-start`, `padding-block`) so right-to-left layouts mirror correctly, and test with real text rather than lorem ipsum because line breaking and word length vary sharply between languages.
