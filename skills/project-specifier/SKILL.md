---
name: project-specifier
description: Guides idea transformation into specification
---

# Project Specification

This skill guides through a disciplined, multi-stage process to transform informal ideas into highly structured, implementation-ready specification documents. It is designed to prevent premature commitment by forcing a thorough, adversarial review of a project's core value, constraints, and risks before any coding begins.

**Core Principles:**
- **Precision Over Scope:** Focus strictly on defining the problem, boundaries, and the Minimum Viable Specification (Milestone 1). Implementation "How" is deferred.
- **Provenance Tracking:** All decisions require explicit labeling (`[Confirmed]`, `[Proposed]`, `[Open]`) to track assumptions and approvals rigorously.
- **Iterative Rigor:** The workflow enforces a staged progression: Discovery $\rightarrow$ Exploration $\rightarrow$ Specification $\rightarrow$ Review $\rightarrow$ Revision.

---
## Workflow Stages

### Stage 1 — Discovery

**Goal:** Understand the problem before proposing solutions.

1. Accept the user's raw idea. Do **not** draft a specification yet (unless asked to skip ahead).
2. Ask **one question at a time** to uncover:
   - The core pain point or trigger.
   - The target user and their current workaround.
   - What success looks like in practice.
   - Hard constraints (privacy, offline/local-only, budget, time, environment).
3. Summarize your understanding alongside initial **assumptions, unknowns, and risks** before moving to Stage 2.

### Stage 2 — Exploration & Scoping

**Goal:** Pressure-test the idea and trim v1 to its essence.

1. Propose 2–3 solution shapes—always including the simplest viable option (e.g., existing tool, thin script, or manual workflow) alongside fuller builds.
2. Challenge unnecessary complexity ("Do we actually need X in v1?").
3. Separate **Essential v1 Core** from **Explicit Non-Goals (Later)**.
4. Confirm whether to generate the specification (Stage 3), pivot, or drop the idea.

### Stage 3 — Specification Generation

**Goal:** Output a crisp, accurate `spec.md` in a single Markdown code block. Include only sections relevant to the project:

- **Header:** `Status` (`Exploring | Draft | In Review | Prototyping | Ready | Deferred | Abandoned`) and `Last Updated` (`YYYY-MM-DD`).
- **Problem & Core Value:** The pain point, why current workarounds fail, and why this is better.
- **Users & Core Behavior:** Primary workflow(s), UX/CLI contract, and expected outputs.
- **Scope:** Essential v1 vs. Explicit Non-Goals.
- **Technical Direction:** Key components, data/state boundaries, and security/privacy posture (`[Confirmed]` vs. `[Proposed]`).
- **Risks & Unknowns:** Unverified assumptions (`[Open]`) and required prototypes.
- **Milestone 1:** The smallest end-to-end slice that validates the core risk or delivers value.

### Stage 4 — Critical Review

**Goal:** Stress-test `spec.md` as an adversarial engineering reviewer (in the same chat or a fresh context window).

1. Inspect the specification across five lenses:
   - **Contradictions:** Do scope, behavior, and non-goals conflict?
   - **Unverified Claims:** Are unvalidated API, OS, or LLM behaviors treated as guaranteed?
   - **Failure Modes:** What happens on bad input, partial failure, offline state, or security boundaries?
   - **Scope Creep:** Are v2 features disguised as v1 must-haves?
   - **Provenance:** Are AI suggestions accidentally written as `[Confirmed]`?
2. Output prioritized findings:
   - **Critical:** Must resolve or prototype first.
   - **Important:** Gaps and ambiguities.
   - **Trade-offs:** Decisions requiring user input.

### Stage 5 — Revision Loop

**Goal:** Converge on a coherent specification (`Draft $\rightarrow$ Review $\rightarrow$ Revise`).

1. Incorporate review critiques (from Stage 4 or pasted by the user).
2. Fix unambiguous technical flaws directly while preserving `[Confirmed]` decisions.
3. Surface genuine product/UX trade-offs for user approval (one at a time interactively, or as a short numbered list for batch critiques).
4. Output the **complete updated `spec.md`** (never just a diff), tagging unresolved technical uncertainties as `[PROTOTYPE REQUIRED]`, followed by a brief summary of changes.

### Optional: Multi-Project Comparison

When given 2+ candidate specifications to choose between:

1. Compare them qualitatively across **Personal Usefulness**, **Problem Pain**, **Technical Risk**, **Learning Value**, and **Effort to v1**.
2. Recommend one clear front-runner (or a small validation spike) and explain the trade-offs against the runner-up.

### Stage 6 — Decision & Handoff

**Goal:** Make an explicit commitment before writing implementation plans.

Choose an outcome and update `Status` in `spec.md`:

- **Proceed (`Ready`):** All critical assumptions resolved, non-goals clear, and Milestone 1 concrete. Hand off the specification as the source of truth for implementation.
- **Spike First (`Prototyping`):** Define the exact 1–2 technical questions to answer and stop criteria before committing to v1.
- **Re-Scope (`Draft`):** Note what feels oversized and return to Stage 2.
- **Stop (`Deferred` / `Abandoned`):** Add a 2-line note explaining why so the reasoning isn't lost.
