# Copywriting for Interfaces

Words appear in a design for one reason: to make it easier to understand and use. They are design content, not decoration. Copy can make a page feel as templated as a gradient can, and bad copy is often what a reader remembers first. Bring the same intentionality and minimalism to words that you bring to spacing and color.

## Contents

1. Principles
2. Voice: three adjectives, a do and a don't
3. Patterns for common elements
4. Inventing placeholder content
5. Marketing and hero copy
6. Words and phrases that signal generated text
7. Numbers, dates, units, and names
8. Length, truncation, and translation

## 1. Principles

Before writing anything, ask what this element needs to say and what the person should do next. Let each written element do exactly one job: a heading names, a sentence explains, a button acts.

Write from the end user's perspective and name things the way they would. A user manages notifications, not webhook configuration; they save a draft, not persist a record. Describe what something is or does in plain terms rather than selling it. Being specific and legible to a newcomer always beats being clever.

Use active voice and plain verbs, in sentence case. Cut filler, hedges, and throat-clearing. Prefer concrete nouns and numbers to adjectives. If a sentence still makes sense after you delete it, delete it.

Keep a consistent vocabulary. An action keeps the same name through the whole flow: the button that says "Publish" produces a toast that says "Published", and the item appears in a list called "Published". The words are the signposting people use to learn their way around, and consistency is what lets them do it.

## 2. Voice: three adjectives, a do and a don't

Write the voice into the design plan in three adjectives drawn from the subject and audience (for example "plain, dry, exact" for a compliance tool; "warm, specific, unhurried" for a pottery studio), plus one example of a sentence that sounds right and one that sounds wrong. This gives you a test for every string. A calm clinic shouldn't say "Oops! Something went wrong!"; a game publisher may well say "The dice have spoken, and they say no."

Match tone to the reader's state. Anxious readers (health, money, legal) need calm, plain, and specific language with no jokes. Experts want brevity and precise terms. First-timers want the next step and the reason for it.

## 3. Patterns for common elements

**Buttons and links.** Say exactly what happens: "Save changes", "Send invoice", "Book the 9:40 train", not "Submit", "Go", "Click here", or "Learn more". Start with a verb. Keep primary labels to one to three words. For destructive actions, name the object: "Delete project", not "Delete".

**Headings.** State what the section is or what the reader will get, not a slogan. Prefer "How shipping works" to "Delivery, reimagined". A heading should make sense when read alone in a list of headings.

**Form labels and helper text.** Labels name the thing ("Work email"). Helper text appears before the error and says the constraint ("Use at least 12 characters"). Placeholder text, if used, shows an example, never the label.

**Errors.** Say what went wrong and how to fix it, in the interface's voice and not a person's. Do not apologize, blame the user, or joke. "That card was declined. Check the number or try another card." Not "Oops! Something went wrong." If you cannot say what happened, say what the person can do next.

**Empty states.** An empty screen is an invitation to act, not a mood. Say what belongs here and offer the one action that fills it: "No orders yet. Orders appear here after your first checkout. Browse the shop."

**Confirmations.** Say what happened, in the same words as the action: "Changes saved." Place it near the action, and let it fade. Offer undo for destructive or hard-to-reverse actions.

**Dialogs.** The title is the question, the body gives the consequence, and the buttons are verbs that restate the choice: "Delete project" and "Keep project", rather than "OK" and "Cancel".

**Onboarding and tooltips.** Say only what is needed to take the next step, and let people skip it. Do not explain obvious controls.

**Navigation labels.** Use the words your users use, short and distinct. Avoid brand-invented names for ordinary things ("Workspaces" for "Projects") unless the brand vocabulary is genuinely established.

## 4. Inventing placeholder content

Lorem ipsum hides layout problems and flatters the design. Generic placeholder copy ("Feature one", "Your tagline here", "John Doe") does the same. When the brief provides no real content, invent plausible, concrete content from the subject vocabulary and mark it clearly as placeholder in your hand-off.

Make the content varied in length, because real content is uneven: one name is long, one is short; one description wraps to three lines, one to one. Include awkward but realistic cases (a long compound surname, a very large number, a date in the past, a missing optional field) so the design is tested against them. Give items real-sounding specifics: product names, places, quantities, dates, and prices that belong to the subject. Avoid famous brand names, and avoid real people's names and real private data.

## 5. Marketing and hero copy

Lead with what the thing is and who it is for, in the first line, in plain language. Then offer one proof point (a concrete number, a named example, a real constraint) rather than a list of adjectives. A strong hero line can usually be read aloud to a stranger who then understands what you sell.

Prefer specifics to superlatives. "Hand-thrown stoneware, fired in a wood kiln in batches of 40" beats "Beautifully crafted pottery for modern living". Prefer verbs to abstractions. Cut "best-in-class", "world-class", "cutting-edge", "next-generation", and similar words, which say nothing.

Calls to action should state the next step and, where relevant, what it costs or commits: "Start a free 14-day trial", "See the firing schedule", "Request a quote in 2 minutes". One primary call to action per view.

Social proof should be real and specific: a named person with their role and a sentence about a result, with a number where possible. Do not invent testimonials, logos, user counts, or press mentions; if you need placeholders, label them as such.

## 6. Words and phrases that signal generated text

These patterns appear in a large share of generated copy, and readers have learned to skip them. Avoid them unless the brief or subject truly needs them.

Verbs and framing: elevate, unlock, empower, supercharge, streamline, leverage, harness, reimagine, revolutionize, seamless, effortless, game-changing, cutting-edge, robust, holistic, tailored, curated experience, journey. Openers: "Welcome to...", "In today's fast-paced world...", "Whether you're a... or a...". Structures: three parallel taglines in a row; "Not just X, but Y"; "X, without the Y"; every sentence ending in a rhetorical flourish; a colon-and-fragment label such as "Speed — built in." Punctuation: stylistic em dashes in nearly every sentence, and spaced em dashes in labels.

The fix is not to swap in synonyms but to say the actual, specific thing.

## 7. Numbers, dates, units, and names

Use digits for quantities in interfaces. Put a non-breaking space between a number and its unit (`5&nbsp;km`). Use the locale's date and number formats via `Intl.DateTimeFormat` and `Intl.NumberFormat` instead of hard-coding. Use unambiguous dates in copy (12 March 2026) rather than 03/12/26, which is ambiguous across locales. Show relative times ("3 minutes ago") with the absolute time available on hover or focus. State currencies explicitly when they could be ambiguous. Use ISO codes or full names for countries and languages in forms.

Names: do not assume a first-name and last-name structure, a single middle name, or ASCII-only characters. Use one "Full name" field unless you have a real reason to split it.

## 8. Length, truncation, and translation

Plan for text expansion: translation commonly makes strings 30 to 40 percent longer (German, Finnish) and can run much shorter in CJK scripts. Avoid fixed-width buttons and containers sized to the English string. Do not build sentences by concatenating fragments, since word order differs across languages; use whole-sentence strings with placeholders.

Truncate deliberately: single-line ellipsis for names and titles in dense lists, with the full text available on hover, focus, or detail view; multi-line clamp (`-webkit-line-clamp`) for previews; never truncate critical information such as prices, warnings, or error messages. Make sure that truncated content still has an accessible full-text equivalent.
