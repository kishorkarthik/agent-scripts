# Subject Grounding

A design for a toy aimed at girls aged eight to eleven and a dashboard for financial analysts should look nothing alike, and the difference does not come from taste. It comes from the subject's own materials, tools, notation, and situation. This file is the method for pulling those out of a brief and converting them into visual decisions.

## Contents

1. The intake: four lines
2. The subject vocabulary
3. Translating vocabulary into decisions
4. Worked examples
5. Audience and situation modifiers
6. The register dials
7. When the brief is nearly empty

## 1. The intake: four lines

Before any visual decision, write these down. Keep each to one line.

Subject: what this thing concretely is. "A weekly-delivery seed library for urban balcony growers" is a subject; "a gardening brand" is a category.

Audience and situation: who looks, and in what circumstance. "A first-time parent, awake at 3 a.m., on a phone, worried" produces a different design than "a clinic administrator at a desk with two monitors".

Primary job: the one thing the page must make someone do or understand. If you list three, rank them, and design for the first.

Proposal and confirmation: if the brief omits any of the above, propose your reading in one sentence and ask the client to confirm. If you cannot ask, state the assumption at the top of your reply and continue. A confident, explicit assumption is more useful than a stalled turn.

## 2. The subject vocabulary

Write eight to ten concrete nouns from the subject's world. Draw from four buckets so the list doesn't collapse into one kind of thing.

Materials and surfaces: what the subject is made of or sits on. Paper stock, brushed steel, unglazed clay, canvas, concrete, linen, vinyl, glass, soil.

Tools and artifacts: what practitioners hold or produce. Calipers, manifests, kiln cones, specimen jars, tide tables, sheet music, prescription pads, punch cards.

Marks and notation: how the field writes things down. Hazard diamonds, stave lines, chess algebraic notation, timetable grids, lab labels, stencils, hand-written price tags, ISO codes.

Places, light, and time: where it happens and how it looks there. Fluorescent warehouse at night, north-facing studio window, platform at 6 a.m., clinic waiting room, harbor in fog.

The test for a good vocabulary is that someone who works in the field would nod at every item. If a noun would fit equally well in a different industry, replace it.

## 3. Translating vocabulary into decisions

Each bucket feeds a different design axis, which is what keeps the result coherent rather than themed.

Materials and light feed color and texture. The palette is sampled from a real material under a real light: the grey-green of an unglazed celadon, the yellow of a safety sticker on matte steel, the cream of a ledger page that has sat in a drawer. Texture, where used at all, should be a material the subject actually has.

Tools and artifacts feed component shape and the hero. A tide table suggests a matrix with a highlighted current column. A prescription pad suggests a ruled form with a perforated edge. A kiln cone suggests a vertical scale with a firing temperature. The hero is often the most characteristic artifact, shown at the scale and in the form it really has.

Marks and notation feed typography and labeling. If the field uses stencil lettering, a stencil-inspired display face is justified. If it uses monospaced codes, a monospace face is justified for those codes, and only those. Notation also tells you what a label should look like: a lab label has a different grammar than a gallery wall label.

Places and time feed layout, density, and mood. A platform-at-dawn app is high-contrast, one-handed, scannable at arm's length. A studio-window portfolio is airy and slow.

## 4. Worked examples

**Ceramics studio selling small-batch tableware.** Vocabulary: stoneware, celadon glaze, kiln cone, thumbprint, cracked slip, wax resist, shino, firing log, wedging table, north window. Decisions: palette from three real glazes against raw clay body; a firing-log table (date, cone, atmosphere, result) used as the structural motif for product listings; type pairing a sturdy text serif with a small, plain sans for the log; hero is a single piece photographed on the wedging table with its glaze recipe annotated as handwritten margin notes; the one bold thing is the firing-log listing, which replaces generic product cards.

**Freight operations dashboard.** Vocabulary: manifest, container stencil, hazard diamond, dwell time, demurrage, gate-in, yard map, bill of lading, forklift yellow, wet concrete. Decisions: palette of concrete greys with one forklift-yellow reserved for exceptions only, so yellow means "needs action" everywhere; a condensed industrial face for container IDs and a neutral grotesque for everything else; tabular figures throughout; the hero is the live exceptions list, not a vanity metric; the one bold thing is the yard map as a navigation surface.

**Pediatric clinic with a booking flow.** Vocabulary: sticker chart, tongue depressor, growth percentile curve, waiting-room fish tank, appointment card, bandage strip, pastel crayon, height chart on a doorframe. Decisions: warm, low-contrast-but-accessible palette sampled from bandage and crayon tones; rounded, friendly sans at a generous size for anxious readers; the growth-curve line as a recurring graphic element; single-column flow with one question per screen for the booking; the one bold thing is a doorframe height-chart motif as a progress indicator.

**Tabletop game publisher.** Vocabulary: card back, rulebook spread, meeple, dice tray, felt, box lid, punchboard, errata sheet, play-test notes, shelf spine. Decisions: layout built like a rulebook spread, with margin icons and numbered rules (numbering is justified because rules are a real sequence); a display face with the hand-lettered feel of box art and a very readable serif for rules; spot color from a printing process (spot orange, spot teal on cream stock); the one bold thing is the box-lid-opening transition on the featured game.

**Regional rail timetable app.** Vocabulary: departure board, platform number, split-flap display, timetable grid, delay minutes, season ticket, 6 a.m. platform, tannoy. Decisions: dark ground with high-contrast amber-on-charcoal departure-board colors only in the board component; a clear text grotesque everywhere else; tabular figures and fixed-width time columns; one-hand reachable controls at the bottom; the one bold thing is the split-flap update animation when a time changes, as an answer to a real data change.

**Financial compliance tool.** Vocabulary: audit trail, ledger rule, redline, stamp, binder tab, sign-off, exception report, footnote, control number. Decisions: calm paper-white ground, ink-blue text, a single red reserved for redlines and breaches; serif for narrative, sans for tables; footnote-style annotations as a real feature; dense, left-aligned, no hero spectacle; the one bold thing is a redline diff view that is genuinely excellent.

## 5. Audience and situation modifiers

After the subject, adjust for how and where the page is used. Each of these changes concrete values rather than vibes.

One-handed or on a moving vehicle: larger targets, controls in the lower half, fewer simultaneous choices, higher contrast, no hover-only affordances.

Anxious or stressed reader (health, money, legal): lower density, plainer words, explicit next steps, calm color, no urgency theater, generous line-height.

Expert repeat user: higher density, keyboard shortcuts, consistent positions, minimal decoration, tabular numbers, no onboarding that cannot be dismissed.

First-time visitor evaluating a stranger: the hero must establish what this is within five seconds; proof (real examples, real numbers, real people) matters more than claims.

Reading long-form: measure of 55 to 72 characters, body at 18 to 20px, quiet chrome, strong typographic hierarchy.

Low bandwidth or older devices: no heavy video, system fonts or one small web font, minimal JavaScript, progressive enhancement.

## 6. The register dials

Place the project on five dials with a single word each, because the combination implies many downstream decisions. Write the five words into the design plan.

Density: airy, balanced, dense. Warmth: cool, neutral, warm. Formality: playful, plain, formal. Energy: still, steady, kinetic. Age or era feel: contemporary, timeless, retro or period. Pick a coherent set: dense, cool, formal, still usually means a professional tool, while airy, warm, playful, kinetic suggests a children's or lifestyle product. Surprising combinations (dense, warm, playful) are where distinctiveness often lives, but only if they fit the subject.

## 7. When the brief is nearly empty

A brief like "make a dashboard" or "build a landing page" has no subject. Do not pick the generic subject (a SaaS analytics product), since that produces the generic design. Instead, invent one concrete subject yourself, make it specific enough to have a vocabulary, and tell the client what you chose and that it can be swapped. If memory or conversation context hints at what they are building, use that instead. If the brief is for a design system or component library with no product, choose a concrete showcase scenario (for example, a field-guide app for birders) so the system has something real to express itself against.
