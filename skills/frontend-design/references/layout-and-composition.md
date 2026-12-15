# Layout and Composition

Layout is where the structural idea of a design lives. A distinctive page has one clear organizing idea that follows from the subject, a grid it obeys, a rhythm of space, and a small, consistent system of shape and depth. This file offers a menu of structural ideas with wireframes, then the supporting systems.

## Contents

1. Choosing the structural idea
2. Nine structural archetypes (with wireframes)
3. Choosing the hero
4. Grid, alignment, and whitespace
5. Spacing scale and rhythm
6. Shape: radii, borders, and depth
7. Density
8. Imagery and media
9. Responsive strategy
10. Application UI: tables, forms, navigation, empty states
11. Data display

## 1. Choosing the structural idea

Pick the organizing idea before the visual style, and state it in one sentence: "The page is a firing log", "The page is a departure board", "The page is a rulebook spread." The idea should come from the subject's artifacts and notation (see `subject-grounding.md`). Sketch two candidate wireframes in ASCII, compare them against the primary job of the page, and choose one, writing a line on why. Rejecting a wireframe on purpose is how you avoid shipping the first one.

## 2. Nine structural archetypes

Each is a starting point to adapt, not a template. Note when each fits and what to watch.

**Ledger or index.** A list of rows is the hero. Each row carries structured fields and expands on interaction.

```
+--------------------------------------------------+
| Title                                  [filter]  |
+--------------------------------------------------+
| 2026.03  Celadon bowl   cone 10  reduction   $48 |
| 2026.03  Shino mug      cone 10  reduction   $36 |
| 2026.02  Tenmoku plate  cone 10  oxidation   $62 |
+--------------------------------------------------+
```

Fits catalogs, archives, logs, schedules, directories, and anything with comparable records. Watch for tiny tap targets on mobile and rows that all look identical; use type hierarchy within the row to carry the scan path.

**Specimen sheet.** One object, shown large and still, with annotations pointing at its parts.

```
        label --.        .-- label
                 \      /
                 [ OBJECT ]
                 /      \
        label --'        '-- label
```

Fits a single hero product, a typeface, a place, or an instrument. Watch that annotations remain legible on mobile (convert to a numbered list below the object) and that the object is real, not a placeholder rectangle.

**Split with sticky panel.** One column scrolls while the other stays pinned.

```
+----------------+---------------------+
| sticky         | scrolling content   |
| summary or     | section             |
| object         | section             |
|                | section             |
+----------------+---------------------+
```

Fits comparisons, configurators, long explanations that reference one persistent object, and documentation. Watch that the sticky element is shorter than the viewport and collapses to the top on narrow screens.

**Asymmetric column with margin notes.** A narrow main column with generous margins that hold notes, figures, and citations, in the manner of Tufte or a scholarly edition.

```
+----------+--------------------+--------+
| margin   | main text          | margin |
| note     | main text          | figure |
+----------+--------------------+--------+
```

Fits essays, research, case studies, and documentation where side material is substantive. Watch that notes fold inline on small screens.

**Poster stack.** Type is the image: very large lines stacked with deliberate rhythm and a small amount of supporting content.

```
+----------------------------------+
| HUGE                             |
| LINE TWO                         |
|           small supporting text  |
+----------------------------------+
```

Fits events, campaigns, manifestos, and brands whose voice is the product. Watch performance of very large type and line-breaking at narrow widths; set sizes with `clamp()` and test the longest word.

**Matrix or timetable.** A two-dimensional grid where both axes mean something.

```
         Mon   Tue   Wed   Thu
 09:00   [ ]   [x]   [ ]   [ ]
 10:00   [x]   [ ]   [x]   [ ]
```

Fits schedules, comparisons, availability, pricing by tier and feature, and status boards. Watch horizontal overflow; give the grid its own scroll container with a sticky header and first column.

**Workbench.** An application layout with tool panels surrounding a central working area.

```
+------+----------------------+--------+
| tool | canvas / main work   | inspect|
| rail |                      | panel  |
+------+----------------------+--------+
| status bar                           |
+--------------------------------------+
```

Fits editors, dashboards with a primary view, builders, and admin tools. Watch for panels that fight for attention; give each a clear job and let the center breathe.

**Pinned-object scroll narrative.** One visual object persists while text steps change its state.

```
+--------------------+  step 1
| [ OBJECT state A ] |  step 2
| [ OBJECT state B ] |  step 3
+--------------------+
```

Fits explaining a process, a product's anatomy, or a dataset's story. Watch for accessibility (provide the content as real text, not just animation) and reduced-motion behavior. This is also the natural home of the page's one orchestrated moment.

**Contact sheet or catalogue.** A dense, uniform grid of items with consistent captions, where variation comes from the content, not the container.

```
[img][img][img][img]
 cap  cap  cap  cap
[img][img][img][img]
```

Fits portfolios, collections, and product ranges. Watch the "identical rounded cards with the same shadow" look; use a flat contact-sheet treatment with a thin gap and captions as typography, not as cards.

## 3. Choosing the hero

The hero is the first thing anyone sees. Open with the most characteristic thing in the subject's world, in the form that suits it. Ask what a person in this field would put on the cover.

A product people operate: a live, working fragment of the product, not a screenshot in a browser frame. A physical object or place: a photograph with a specific crop, grade, and caption, or a measured illustration. A data tool: a real chart with plausible data, annotated with what to notice. A practice or person: a statement set in the page's most expressive type treatment. A service with a process: the first step made interactive. A publication: the lead story's headline as a headline, treated as an editorial opening. An event: date, place, and one defining image or type treatment, with the action to register immediately visible.

The big number with a small label, a row of supporting stats, and a gradient accent is the default hero. Use it only when the brief truly is about one headline number.

## 4. Grid, alignment, and whitespace

Choose a grid and obey it. Twelve columns is a flexible default; but a four-column grid for a poster stack, or a single strong column with a margin rail, can be more distinctive and more disciplined. Align elements to the grid or deliberately break it for the one bold moment, never half-heartedly.

Alignment: left-aligned for anything read. Centered for short, ceremonial statements, never for paragraphs of more than two or three lines. Right-aligned for numbers in columns (so decimals line up). Justified only with sufficient width, hyphenation (`hyphens: auto` with `lang` set), and a font with good spacing; otherwise it makes rivers.

Whitespace is structure. Use more space between groups than within them (the proximity principle), and keep margins consistent. Crowded pages usually need fewer elements rather than smaller ones.

## 5. Spacing scale and rhythm

Define a scale with named steps and use only those values. A workable scale on a 4px base: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Name them (`--space-1` through `--space-10`) and fluidly scale the larger steps with `clamp()` so section spacing breathes on wide screens and tightens on phones.

Establish vertical rhythm: one layout class owns the space between sections, and components own only their internal spacing. This single rule prevents the most common CSS bug in generated pages, where a section rule and a component rule both set padding and cancel each other. Use `gap` on flex and grid containers instead of margins on children, and use the lobotomized owl (`* + *`) or a `.stack` utility for flow spacing.

## 6. Shape: radii, borders, and depth

Choose a small shape system and keep to it. Pick at most two radii and assign each a role (for example 2px for controls and inputs, 12px for containers), or commit to square corners on purpose. A single radius on every element regardless of hierarchy is a tell.

Choose one depth strategy. Options: borders only (flat, precise, good for tools), tonal layering with no borders or shadows (surfaces differ in lightness), a single considered shadow (soft for approachable, hard offset for graphic and playful), or a mix with clear roles (borders for structure, shadow only for things that float, such as menus and dialogs). Avoid giving every card the same soft grey shadow, which is a tell. If you use shadows, tint them with the ground hue rather than pure black, and keep the light direction consistent.

Borders should encode structure. Use them to group, separate, or mark state; not to outline every element.

## 7. Density

Density should come from the audience and task. Airy suits reading, brand moments, and first-time visitors. Dense suits expert repeat users who compare many items. Choose per surface, not globally: a dense data table can sit inside an airy page.

To raise density without making clutter, tighten line-height and padding together, reduce type size by one step, use tabular figures, rely on alignment instead of containers, and cut decoration. To lower it, increase measure of whitespace around groups, enlarge type, and reduce the number of simultaneous choices.

## 8. Imagery and media

Use real or subject-specific imagery. Stock photography of smiling people at laptops is the single most generic choice available. Where you cannot supply photographs, use illustration, diagram, typography, or data as the imagery. Crop with intent: tight crops feel intimate and confident; wide crops feel environmental.

Give images a consistent treatment (a shared grade, aspect ratio, and corner treatment). Always define an `aspect-ratio` or intrinsic `width` and `height` so layout does not jump. Use `object-fit: cover` with a considered `object-position`. Serve responsive sizes with `srcset`, use modern formats, and lazy-load below the fold. Provide alt text that describes what matters about the image; use empty `alt=""` for purely decorative images.

For icons, choose one family and one stroke weight, and size them to the text they sit with. Do not put icons in colored circles as the default feature treatment.

## 9. Responsive strategy

Design mobile-first at 360px, then expand. Reflow rather than shrink: columns stack, side-by-side becomes sequential, tables get a scroll container or transform into stacked records, annotations move inline. Use container queries (`@container`) so components adapt to the space they are given, not just the viewport. Prefer intrinsic layouts (`grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr))`, `flex-wrap`, `min()`, `clamp()`) to long lists of breakpoints.

Verify at roughly 360, 600, 820, 1024, 1280, and 1600 pixels, plus landscape phone and 200 percent zoom. Test with the longest realistic strings (long names, long German words, big numbers). Check that nothing scrolls horizontally except deliberate scroll containers, that tap targets are at least 44px, and that fixed headers do not consume a large share of a short viewport.

## 10. Application UI: tables, forms, navigation, empty states

**Tables.** Right-align numbers and use tabular figures; left-align text. Keep header rows sticky. Use zebra striping or horizontal rules, not both. Show units in the header, not in every cell. Provide sorting and filtering where the data warrants it, and show current sort state clearly. On narrow screens, either scroll within a container with a sticky first column or restructure rows into labeled stacks.

**Forms.** Put labels above fields, always visible (placeholders are not labels). Group related fields; one column is faster to complete than two. Mark optional fields rather than required ones when most are required. Validate on blur and on submit, show errors next to the field with specific instructions, and move focus to the first error. Use appropriate `type`, `inputmode`, and `autocomplete` attributes. Make the primary action's label say exactly what happens.

**Navigation.** Keep the number of top-level items small (five or fewer) and name them by what users want, not by system architecture. Show current location. On mobile, keep primary actions reachable by thumb. Avoid mega-menus for sites with few pages.

**Empty states.** An empty screen is an invitation to act: say what belongs here and give the one action that fills it. **Loading states.** Use skeletons only when the shape of the content is known, otherwise a quiet inline indicator; never block the whole screen for a partial load. **Error states.** Say what happened, what the person can do, and keep their work.

## 11. Data display

Maximize information per pixel without clutter: remove chart junk (heavy gridlines, redundant legends, 3D effects, drop shadows), label directly, and annotate the one thing to notice. Start bar charts at zero. Use small multiples for comparisons instead of overloading one chart. Show uncertainty where it exists. Give every chart a title that states the finding rather than the topic ("Delays doubled after the timetable change", not "Delays by month"). Provide a data table or text summary alternative for screen reader users.
