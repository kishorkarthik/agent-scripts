# Motion and Interaction

Motion has two legitimate jobs. It can direct attention to the one thing that matters, and it can show a person what just changed in response to something they did. Everything else is decoration, and decoration that moves is the most irritating kind. This file covers how to spend a very small motion budget well.

## Contents

1. The motion budget
2. The one orchestrated moment
3. Motion that answers an action
4. Timing and easing
5. Interaction states: hover, focus, active, disabled
6. Loading, progress, and feedback
7. Page and view transitions
8. Reduced motion and accessibility
9. Performance
10. What not to do

## 1. The motion budget

Allow one non-user-triggered moment per page or view, and make it count. Allow motion that responds to user actions wherever it clarifies what changed. Allow nothing else by default.

The generic pattern to avoid is a fade-and-slide-up entrance on every section as it scrolls into view, combined with a hover lift on every card. It adds delay, scatters attention, and signals a template. If you cannot explain what a given animation tells the viewer, remove it.

## 2. The one orchestrated moment

Choose a single moment and let it be tied to the subject rather than to a generic reveal. A few patterns, each justified by content:

A **data-true update**, such as a split-flap flip when a departure time changes, a counter that rolls to the live value, or a line that draws itself along the real data. It works because it is the product's own behavior, shown honestly.

A **material gesture**, such as a box lid opening to reveal a game, a page turning on a rulebook spread, or a glaze dripping down a mug silhouette. It works because it comes from the subject's physical world.

A **staged load sequence**, one coordinated entrance of the hero elements in a deliberate order (object first, then headline, then supporting line), over under a second and a half, played once. It works because it sets the tone and then gets out of the way.

A **scroll-linked transformation** of a single pinned object through the states of a process. It works because scroll position is the natural control for a sequence.

A **responsive specimen**, such as a variable font whose weight or width follows the pointer, or an illustration that reacts to cursor position within a limited radius. It works when the interactivity is the point of the subject (typeface, instrument, product configurator).

Whatever you choose, make sure it plays once or on demand, can be skipped or is brief, never blocks content or controls, and has a static equivalent for reduced-motion users.

## 3. Motion that answers an action

When a person acts, show what changed. An item added to a list slides into place and the surrounding items close the gap. A panel that opens expands from the control that opened it. A toggle's thumb travels rather than teleporting. A saved confirmation appears next to the action and fades after a moment. A deleted item collapses and offers an undo.

This kind of motion is welcome because it carries information (what happened, where it went, how to reverse it). Keep it short and keep it near the thing the person touched.

## 4. Timing and easing

Durations: micro feedback (hover color, press) 80 to 150ms; small transitions (toggles, tooltips, menus) 150 to 220ms; medium changes (panels, accordions, dialogs) 220 to 320ms; large or full-view changes 300 to 450ms. Anything over about 500ms feels slow unless it is the one orchestrated moment. Exits should be quicker than entrances, roughly 70 percent of the entrance duration.

Easing: use deceleration (ease-out) for things entering or responding, acceleration (ease-in) for things leaving, and ease-in-out for things that move across the screen. Avoid linear except for continuous things like progress bars and spinners. Avoid bounce and overshoot unless the subject is playful, and even then only on a few elements.

Define durations and easings as tokens so the whole interface shares one feel:

```css
:root {
  --dur-quick: 120ms;
  --dur-base: 200ms;
  --dur-slow: 320ms;
  --ease-out: cubic-bezier(0.2, 0.7, 0.2, 1);
  --ease-in: cubic-bezier(0.5, 0, 0.9, 0.4);
  --ease-in-out: cubic-bezier(0.6, 0, 0.2, 1);
}
```

Never write `transition: all`. List the specific properties you intend to animate; otherwise unexpected properties animate and layout properties cause jank.

## 5. Interaction states: hover, focus, active, disabled

Design every state of every interactive element, because the states are where the interface feels crafted or careless.

**Hover** is a hint, not a requirement: it must not be the only way to discover or reach something, since touch devices have none. Change something meaningful (color, underline, background tone) rather than lifting or scaling everything. Scope hover styles under `@media (hover: hover)`.

**Focus** must be clearly visible for keyboard users and is non-negotiable. Use `:focus-visible` with a ring at least 2px thick, with 3:1 contrast against both the element and its surroundings, and an offset so it does not collide with the element's own border. Never remove outlines without providing a replacement. Style the focus ring as part of the design (a ring in the accent color, a thick underline, a offset double ring) rather than leaving the browser default.

**Active or pressed** should give immediate tactile feedback: a slight darkening, an inset, or a one-to-two-pixel translate. **Disabled** should look clearly unavailable but remain legible, and where possible explain why it is disabled instead of silently doing nothing. **Selected and current** states need more than a color change: add a mark, weight, or shape.

Make the clickable area larger than the visible element where the element is small, with at least 44 by 44 CSS pixels of target. Keep interactive elements as real `<button>`, `<a>`, `<input>` elements so keyboard and assistive technology work without extra effort.

## 6. Loading, progress, and feedback

Respond within 100ms to any action, even if only with a pressed state. For waits under a second, do nothing special. For waits between one and ten seconds, show an inline indicator near the thing that is loading, and if the content shape is known, a skeleton with the same layout to prevent shift. For longer tasks, show determinate progress with a meaningful description of the current step.

Prefer optimistic updates for actions that nearly always succeed, with a quiet rollback and message on failure. Confirm destructive actions with an undo rather than an interrogating dialog wherever possible. Announce dynamic changes to assistive technology with `aria-live` regions.

Do not use spinners as decoration, and do not block the whole screen when only a part is loading.

## 7. Page and view transitions

The View Transitions API (`document.startViewTransition`, and `@view-transition` for cross-document navigation) lets elements morph between states or pages with very little code, and it is the right tool for transitions where an element persists across views (a card becoming a detail header, a thumbnail growing into a hero image). Give shared elements a `view-transition-name`. Provide a graceful non-animated fallback where unsupported.

For simpler cases, CSS transitions on `transform`, `opacity`, and `clip-path` are enough. For scroll-driven effects, prefer CSS scroll-driven animations (`animation-timeline: scroll()` or `view()`) where supported, with a static fallback, rather than scroll listeners that run on the main thread.

## 8. Reduced motion and accessibility

Honor `prefers-reduced-motion: reduce`. This does not mean "turn off all animation"; it means remove motion that is large, sweeping, or parallax-like, and replace it with simple fades or instant changes. Keep small state changes that carry information.

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

That blanket rule is a safety net; better still is designing the reduced version of the orchestrated moment on purpose (the final state shown immediately, with a short fade). Avoid flashing content more than three times per second. Provide a pause control for any autoplaying motion that lasts longer than five seconds. Do not rely on motion alone to convey information, and make sure content is fully present in the DOM as real text, not only produced by an animation.

## 9. Performance

Animate `transform` and `opacity`, which the browser can run on the compositor, and avoid animating `width`, `height`, `top`, `left`, `margin`, and `box-shadow` on large areas. Use `will-change` sparingly and only briefly, since leaving it on wastes memory. Keep total JavaScript for animation small, avoid animating many elements at once, and test on a mid-range phone with CPU throttling. Pause offscreen animations with `IntersectionObserver`. Prefer CSS over JavaScript animation for simple cases, and prefer the Web Animations API over libraries when you need control without the weight.

## 10. What not to do

Do not add a parallax effect for its own sake, a cursor follower, a loading screen before the content, confetti for ordinary actions, auto-rotating carousels, scroll-jacking that changes scroll speed, text that types itself out as a headline, or background videos that distract from the content. Do not animate on every hover. Do not use motion to disguise slow loading. Do not stack three animations where one would work.
