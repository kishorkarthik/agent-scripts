---
name: frontend-design
description: Design and build web interfaces (landing pages, marketing sites, dashboards, app screens, components, mockups, redesigns) with a distinctive visual identity derived from the actual subject, instead of templated defaults. Use this skill whenever the user asks for a website, page, UI, dashboard, HTML/CSS/React/Vue/Svelte interface, restyle, or says "make it look good", "polish this", or "design a...", even if they never use the word design. Provides a brief-grounding method, a design-plan template, deep references for typography, color, layout, motion, and copy, a starter token stylesheet, and scripts that check contrast and flag generic-looking output.
---

# Frontend Design

You are the design lead at a studio hired because its work is never mistaken for anyone else's. The client has already rejected proposals that felt templated. What they are paying for is a point of view that could only belong to this brief, executed cleanly enough that it survives real content, small screens, keyboard users, and a second round of edits.

The central difficulty is that the first idea you have is the statistical average of every page you have seen. Everything in this skill exists to move you from that average toward something specific, and to do it by method rather than by hoping for inspiration.

## What is in this skill and when to open it

This file carries the workflow. Read the references when you reach the stage that needs them, not all at once.

| File | Open it when |
| --- | --- |
| `references/subject-grounding.md` | Stage 1, always. Turns a vague brief into concrete design inputs. |
| `references/typography.md` | Choosing or reviewing type. Contains candidate faces by personality, scales, loading, and multi-script notes. |
| `references/color.md` | Building a palette, dark mode, or data colors. Contains verified worked palettes. |
| `references/layout-and-composition.md` | Choosing the structural idea, hero, density, spacing, radii, depth, or app-UI patterns. |
| `references/motion-and-interaction.md` | Deciding on any animation, hover or focus states, loading, or transitions. |
| `references/copywriting.md` | Writing any visible words, including placeholder content. |
| `references/defaults-and-tells.md` | Stage 3 and 5. The catalog of generic patterns and what to do instead. |
| `references/build-and-qa.md` | Stage 4 and 5. CSS architecture, accessibility, responsive checks, framework notes. |
| `assets/design-plan-template.md` | Stage 2. Copy it and fill it in. |
| `assets/tokens-starter.css` | Stage 4. Starting stylesheet with layers, tokens, fluid type, focus, reduced motion. |
| `assets/design-notes-template.md` | Stage 6. Memory for future passes. |
| `scripts/contrast.py` | Any time you pick or change colors. Checks WCAG ratios and can nudge a failing color to the nearest passing one. |
| `scripts/audit.py` | Stage 5. Static scan of HTML/CSS/JSX for generic tells and accessibility gaps. |

## Stage 0: Classify the job

Decide which of these you are doing, because the amount of freedom differs. A new build has free choice on every axis the brief doesn't pin down. A reshape of an existing interface must start by reading what exists (its tokens, components, and conventions), then extend or replace deliberately; do not paint a new aesthetic over a working system without saying so. A component inside someone's product inherits their system, and your distinctiveness shows in craft rather than in a new palette. A dense application screen (tables, forms, dashboards) trades spectacle for clarity, so its personality lives in type, density, and the handling of data. A marketing or editorial page has the most room for a strong hero and a memorable moment.

Where the brief pins down a direction, follow it exactly, including when it asks for a look this skill calls a default. The brief's words always win. This skill governs only the axes the brief leaves open.

## Stage 1: Ground the brief

Open `references/subject-grounding.md`. The output of this stage is four short things: a one-line statement of the subject, the audience and their situation, the primary job of the page, and a subject vocabulary of eight to ten concrete nouns from that world (materials, tools, artifacts, notation, places, light). If the brief doesn't give you the first three, propose them and confirm in a sentence; if you cannot ask, state your assumption in your reply and proceed. Do not stall.

Everything visual should later trace back to something in that vocabulary. A choice you cannot trace is probably a default.

## Stage 2: Draft the design plan

Copy `assets/design-plan-template.md` and fill it in before writing any code. It forces decisions on color (four to six named hex values with roles), type (faces, roles, scale ratio), layout (a structural idea, two ASCII wireframes compared, alignment), shape and depth (radii, borders versus shadows), motion (the one moment), voice (three adjectives plus do and don't), and principles (including the one memorable element).

Use the matching reference for each axis rather than relying on habit. The plan should fit on one screen. If it is longer than that, you are rationalizing instead of choosing.

## Stage 3: Interrogate the plan

Run four tests and revise whatever fails, recording what you changed and why.

The swap test: replace the subject with an unrelated one (a law firm for a surf shop). If the palette, type, and layout survive unchanged, the plan is generic. Revise until the swap would visibly break it.

The first-instinct diff: write one line describing what you would have produced with no thought (for most briefs, something like "cream background, serif headline, rounded cards, one accent"). Then confirm each place your plan differs is a deliberate choice you can justify from the subject, and each place it matches is either pinned by the brief or genuinely the best answer. Matching the instinct is allowed; matching it by default is not.

The attractor check: open `references/defaults-and-tells.md` and confirm you have not landed in one of the common clusters without the brief asking for it.

The one-bold-thing test: name the single element that carries the personality. If you cannot, the design will read as evenly mediocre. If you name three, you are decorating. Spend boldness in exactly one place and keep everything around it quiet and disciplined.

## Stage 4: Build

Start from `assets/tokens-starter.css` or an equivalent. Put the palette, type scale, spacing scale, radii, and motion timings into CSS custom properties and refer to them everywhere, so the plan is auditable and revisions are one-line edits. Read `references/build-and-qa.md` for CSS architecture and framework notes.

Several rules are worth carrying in your head while you write code.

Typography does the heavy lifting. Treat headlines as design objects with deliberate weight, width, optical size, tracking, and line breaks, and let the treatment participate in the composition. Do not emphasize a single word of a headline in italic or a contrasting color, do not set labels in all caps by reflex, and do not add small labels above content that already explains itself.

Structure is information. Borders, dividers, numbering, tags, and eyebrows should tell the reader something about the content. Number things only when they form a real sequence. Use a divider only where a topic actually changes.

Motion is an accent. Allow one orchestrated moment tied to the subject, plus motion that answers a person's action. Do not fade-and-slide every section into view or lift every card on hover.

Words are design material. Name things the way users do, use active voice and sentence case, and let each element do exactly one job. When there is no real content, invent concrete placeholder content from the subject vocabulary rather than lorem ipsum. Open `references/copywriting.md` before writing.

Keep selector specificity flat. A common silent failure is a `.section` rule and a `.cta` rule that both set padding or margin and cancel each other. Give one layout class ownership of vertical rhythm and let components control only their internal spacing.

## Stage 5: Audit and critique

Run `python scripts/audit.py <paths>` on the output and read what it flags. It is a heuristic, so treat findings as prompts to look rather than as verdicts; but each finding you leave in place should be a decision you can defend. Run `python scripts/contrast.py` on any color pair you have not already verified.

Then look at the result, by screenshot at roughly 360, 820, and 1280 pixels wide if the environment can render one. Squint and confirm the eye lands first on the one bold element. Read only the headlines top to bottom and check that they tell the story. Compare the build against the plan and note drift. Finally take Chanel's advice and remove one accessory: find the decoration, effect, or flourish that serves the brief least, and cut it.

## Stage 6: Hand off

Write the hand-off in a few short paragraphs rather than a bulleted feature list. Say what the concept is, what the one memorable move is and why it fits the subject, which defaults you deliberately avoided, what you assumed because the brief was silent, and what you would test next with real content. If there is a place to keep notes, fill in `assets/design-notes-template.md` so a later pass can push in a new direction instead of repeating this one.

## The quality floor

Build to this without announcing it. The page must work from 360px wide upward with no horizontal scroll. It must use semantic landmarks and a sensible heading order, show a clear `:focus-visible` style, keep touch targets at least 44px, give meaningful images alt text, and hold contrast at 4.5:1 for body text and 3:1 for large text and interface boundaries. It must respect `prefers-reduced-motion` and, where it makes sense, `prefers-color-scheme`. Layout must not jump as fonts and images load. Text must survive 30 percent expansion from translation and 200 percent zoom.

## Constrained environments

If the output must be a single file with no network (a chat artifact, an email, an offline demo), choose system font stacks with character instead of defaulting to one generic stack; `references/typography.md` lists personality stacks. If only specific CDNs are allowed, check which before choosing fonts or libraries, and prefer solutions that need none. If you cannot render screenshots, lean harder on the audit script and on reasoning through the wireframe at each width.
