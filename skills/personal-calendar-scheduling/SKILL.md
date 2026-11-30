---
name: personal-calendar-scheduling
description: Schedule and manage personal calendar events around coursework, side gig, and workshop blocks with continuous gap-filling and color coding. Use when the user asks to plan or schedule their day, turn priorities or tasks into calendar events, do multi-day or weekly planning, rearrange existing blocks, add/update/remove time blocks, or check availability.
---

# Personal Calendar Scheduling

Turn daily plans, priorities, and tasks into time-blocked calendar schedules tailored to your core blocks, gap-filling preference, and color coding.

## When to Use

- Plan or schedule a day by default, or do multi-day and weekly planning when requested
- Turn priorities, coursework, side gig, or workshop tasks into calendar events
- Rearrange, update, or remove existing time blocks on request
- Review calendar availability and open slots for specific work

## Workflow

### 1. Gather Context and Check the Calendar

- Identify tasks, priorities, deadlines, fixed commitments, and requested timing from the prompt and conversation.
- Determine the current date, time, and local timezone before creating or updating events.
- Retrieve existing events for the target date or period so existing commitments are preserved and duplicates are avoided.
- Ask concise questions only if critical details are missing and cannot be reasonably inferred.

### 2. Build the Time-Blocked Schedule

- Anchor days around the three core blocks when relevant: **coursework**, **side gig**, and **workshop**, keeping blocks meaningful rather than over-fragmenting every small task.
- Fill available gaps continuously by default rather than leaving arbitrary unscheduled gaps inside the active window, extending work blocks into extra space instead of guessing fixed meal or break windows upfront.
- Work breaks and meals around active blocks naturally; only create explicit break or meal events when present or explicitly requested.
- Respect fixed events, deadlines, and user-stated order or priorities, leaving room to adjust when a request is infeasible.

### 3. Apply Colors and Calendar Changes

- Assign the matching calendar color label and `color_id` whenever creating or updating events:
  - Workshop: Basil (`color_id: "10"`)
  - Coursework: Peacock (`color_id: "7"`)
  - Side gig: Tomato (`color_id: "11"`)
  - Break or meals (when present): Banana (`color_id: "5"`)
  - Morning or evening routine: Cocoa (uses `color_id: "8"` if a numeric API ID is required)
  - Sleep: Graphite (`color_id: "8"`)
  - Writing session: Pistachio (uses `color_id: "2"` if a numeric API ID is required)
  - Commuting: Flamingo (`color_id: "4"`)
- Use the local timezone and avoid inviting attendees unless explicitly requested.
- Only claim events were created or updated after the calendar tool confirms success.

### 4. Report the Result

- Present the resulting schedule chronologically with start and end times, titles, categories or colors, and key notes.
- Summarize what was created, updated, or preserved, along with any unresolved conflicts or follow-ups.

## Gotchas

- Do not pre-carve fixed break or meal slots into the schedule unless asked or present; let core blocks expand into open space and work breaks around them.
- Keep default scheduling focused on the requested day unless multi-day or weekly planning is asked for.
- Distinguish clearly between proposed schedule changes and confirmed calendar updates.