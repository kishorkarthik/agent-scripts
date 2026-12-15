# Color

Color is where generic design shows first and where subject-specific design pays off fastest. The method here replaces mood words ("calm", "premium", "bold") with samples from real materials, then verifies every pairing with `scripts/contrast.py` before anything ships.

## Contents

1. Building a palette from a material
2. Roles and the accent budget
3. Working in OKLCH
4. Contrast targets
5. Verified worked palettes
6. Dark mode
7. Semantic and status color
8. Data visualization color
9. Gradients, texture, and imagery
10. Accessibility beyond contrast

## 1. Building a palette from a material

Start from the subject vocabulary, not from a swatch site. Choose one physical thing under one real light (an unglazed celadon under a north window, a safety-yellow sticker on matte steel, a ledger page that has sat in a drawer) and sample from it. Then build the rest of the palette by asking what that world also contains.

Choose the ground and ink first, because they carry most of the page. Tint the neutrals toward the subject's dominant hue by a small amount (OKLCH chroma of 0.005 to 0.02) so that greys feel like they belong to this world instead of to a framework default. Choose the supporting tones next, then at most one accent.

Name every color by what it is in the subject's world (`--celadon`, `--forklift`, `--redline`) and also give it a role token (`--color-accent`, `--color-ground`). The world name keeps the palette honest; the role token keeps the code flexible.

## 2. Roles and the accent budget

A working palette has four to six named values with roles.

Ground: the main background. Ink: primary text, with enough contrast to read for long periods. Supporting tone or two: panels, secondary text, rules, and large areas that need to be distinct from the ground. Accent: the one color that means "look here" or "act here". Optional signal colors: reserved for status.

The accent budget is roughly five to ten percent of the visible area. If the accent appears on every heading, every border, and every icon, it stops meaning anything. Stronger still is reserving the accent for one semantic job, such as forklift yellow meaning "needs action" on a freight dashboard, so users learn the color as vocabulary.

Pure `#000` and `#fff` are rarely the right black and white. Pick the actual black and white of this world: a warm ink for paper subjects, a blue-black for night and screens, an off-white with a hint of green for a clinical feel. When near-black is tinted, tint it deliberately and by a visible amount; the specific tinted blacks `#0b0b0b` and `#111` appear on so many generated pages that they read as a tell.

## 3. Working in OKLCH

Pick and adjust colors in OKLCH (lightness, chroma, hue), because equal steps in lightness look equal to people, unlike HSL. CSS supports it directly: `oklch(62% 0.14 250)`. Practical rules of thumb:

Build tone ladders by holding hue and chroma roughly constant and stepping lightness (for example 96, 90, 80, 68, 56, 44, 32, 20 percent), then easing chroma down at the extremes since high chroma at very high or low lightness falls out of the sRGB gamut. Keep accent chroma between about 0.10 and 0.20 for sRGB-safe saturation; higher values may clip or look neon on some displays. Check hues next to each other for visual weight: yellows and greens look lighter than blues and purples at the same OKLCH lightness only slightly, but yellows hold far less contrast against light grounds, so use them as fills with dark ink text, not as text.

`scripts/contrast.py --fix` works in OKLCH internally, keeping hue and chroma and nudging lightness until a failing pair passes, which usually preserves the character of the color better than darkening it by eye.

Provide hex fallbacks if you must support older browsers, but modern evergreen browsers all support `oklch()`, `color-mix()`, and `light-dark()`.

## 4. Contrast targets

| Use | Minimum ratio | Script level |
|---|---|---|
| Body text, small text | 4.5:1 | `body` |
| Large text (24px+, or 18.66px+ bold) | 3:1 | `large` |
| Interface boundaries, icons, focus rings, chart marks that carry meaning | 3:1 | `ui` |
| Long-form reading comfort, or a stricter target | 7:1 | `enhanced` |
| Decorative rules and disabled states | no requirement, but do not rely on them to convey information | n/a |

Text over images or gradients needs contrast against the worst part of the image under it, so add a scrim or a solid plate rather than hoping. Always check hover, focus, selected, and disabled states, not just the resting state.

## 5. Verified worked palettes

Each palette below has been checked with `scripts/contrast.py`. Use them as models of the method (a material, a restrained set, a reserved accent), not as templates to paste in; the swap test will fail you if you reuse them on an unrelated subject.

**Ceramics studio (glazes on clay).** Ground `#DAD7CF` stoneware, ink `#25221F` iron oxide, muted text `#5A544D`, celadon `#7FA392` for large areas, cobalt `#284A85` as the accent, glaze-run amber `#C28A2E` for rare highlights. Verified: ink on ground 11.0:1, muted on ground 5.2:1, cobalt on ground 6.1:1, ink on celadon 5.7:1, ink on amber 5.3:1.

**Freight operations dashboard (concrete and signage).** Ground `#E4E5E3` wet concrete, panel `#F4F4F2`, ink `#1B1E20`, muted `#5B6266`, forklift yellow `#F2B705` reserved for exceptions, breach red `#B3261E`. Verified: ink on ground 13.3:1, muted on ground 4.9:1, ink on yellow 9.2:1, red on panel 5.9:1. Yellow is only ever a fill with dark ink on it, never text.

**Pediatric clinic (bandage and crayon).** Ground `#F2F7F9`, ink `#1F3340`, muted `#4F6672`, crayon blue `#2878A1` as the accent (the lighter `#2E7DA6` fails at 4.2:1 and was darkened), bandage peach `#F5C9B0`, sunshine `#F6D365`, grass `#5E9B6B` for confirmation fills. Verified: ink on ground 12.1:1, blue on ground 4.5:1, ink on peach 8.6:1, ink on sunshine 9.0:1.

**Tabletop game publisher (box board and spot inks).** Ground `#CBB58C` box board, paper `#EFE3C8`, ink `#1E1A16`, spot teal `#0E6E6E`, felt green `#2F5D46`, spot orange `#E8501F` as a fill only, with `#BC3600` as the darkened text version (the fill color on paper is only 2.95:1). Verified: ink on ground 8.7:1, teal on paper 4.75:1, paper on felt 5.9:1, ink on orange 4.6:1.

**Regional rail departure board (dark).** Ground `#14171A`, panel `#1E2328`, text `#E9E6DF`, muted `#9AA3A8`, board amber `#FFB000`, delay red-coral `#FF6B5E`, on-time green `#6FCF97`. Verified: text on ground 14.4:1, muted on panel 6.2:1, amber on panel 8.6:1, delay on panel 5.7:1, ok on panel 8.3:1.

**Financial compliance tool (paper, ink, redline).** Ground `#FAFAF7`, ink-blue `#1C2B4A`, muted `#555B66`, redline `#B42318` reserved for breaches and diffs, binder-tab olive `#5B6B3A`, rules `#8E9198` (the lighter `#C9CCD3` fails the 3:1 boundary test at 1.5:1 when rules carry structure). Verified: ink on ground 13.4:1, redline on ground 6.3:1, olive on ground 5.6:1.

Notice the pattern in the fixes: the failures were all accent or boundary colors chosen by eye, which is exactly why the script is part of the workflow.

## 6. Dark mode

Dark mode is a separate design, not an inversion. Do not simply flip light and dark values.

Lower the chroma of accents slightly and raise their lightness, because saturated colors vibrate against dark grounds. Avoid pure black for the ground (it creates harsh contrast and smearing on OLED); use a very dark, subject-tinted value instead. Express elevation with lightness rather than shadows: higher surfaces are slightly lighter, since shadows are nearly invisible on dark. Reduce overall text contrast a little from pure white (about 12 to 15:1 reads comfortably) to limit halation. Recheck every pair, because contrast failures often appear in dark mode only.

Implement with custom properties redefined under `@media (prefers-color-scheme: dark)` and also a `[data-theme="dark"]` override so users can choose. Set `color-scheme: light dark` on `:root` so native controls follow. `light-dark(#fff, #000)` is a compact way to define a token in one place. If the subject is naturally dark (a departure board, a night sky, a studio mixing desk), design dark as the primary and treat light as the variant.

## 7. Semantic and status color

Never encode status by color alone. Pair color with an icon, text label, or shape so it survives color-blindness and grayscale printing. Keep status colors consistent across the product: if amber means warning in one place, it cannot mean "featured" in another.

Choose status hues that are distinct from the brand accent. If your accent is blue, links and info states will collide; if your accent is red, errors lose force. A subject-specific reserved accent (forklift yellow, redline red) can double as the warning color, which has the advantage that users already know what it means.

## 8. Data visualization color

Use categorical palettes of at most six hues, chosen for distinct lightness as well as hue so they remain separable in grayscale. For ordered data use a single-hue sequential ramp rather than a rainbow. For data with a meaningful midpoint use a diverging ramp with a neutral center and colors that are not red and green together. Direct-label series instead of relying on a legend wherever you can. Highlight one series in the accent and render the rest in quiet greys; this reads faster than six competing colors. Marks that carry meaning need 3:1 against the ground.

## 9. Gradients, texture, and imagery

A gradient needs a reason. Gradient washes as ambient decoration behind a hero are one of the most common generated-page tells. Use a gradient when it represents something real in the subject (a sunset, a heat map, a temperature scale, a glaze fade) or to solve a functional problem such as a scrim over an image. If you use a decorative gradient, keep it to two close hues, give it an intentional direction, and make sure the page would still work without it.

Texture should come from a material the subject really has (paper grain for a print subject, felt for a game, concrete for freight) and should be subtle enough that it never reduces text contrast. Prefer one real texture to several decorative effects.

Imagery should be graded to the palette: crop and tone photography so its shadows and highlights sit in the same family as your ink and ground. A duotone or a single consistent grade across all images does more for cohesion than any border or shadow.

## 10. Accessibility beyond contrast

Roughly one in twelve men have some form of color vision deficiency, so test with a simulator for deuteranopia and protanopia. Respect `prefers-contrast: more` by thickening borders and increasing text contrast. Respect `forced-colors: active` (Windows High Contrast) by not relying on background colors to convey state; use borders and `outline` that the system can recolor. Make focus rings at least 3:1 against both the element and the background around it, and at least two CSS pixels thick.
