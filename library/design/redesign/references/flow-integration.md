# Flow Integration

Components don't exist in isolation. Every screen is part of a journey.

## Entry Points

How does the user arrive at this screen?
- **Tab navigation** — user is browsing, low urgency, expects overview
- **Tap from list/card** — user drilled in, expects detail, wants to act
- **Deep link / notification** — user arrives with context, expects immediate relevance
- **First time** — user has no mental model, needs orientation

Each entry implies different expectations. Design for ALL of them.

## Exit Points

Where can the user go from here?
- [ ] Is there always a clear NEXT step? (never a dead end)
- [ ] Can the user go BACK easily? (breadcrumb, back button, gesture)
- [ ] After completing the primary action, where do they land?
- [ ] If they abandon, is progress saved?

## Visual Continuity

Does this screen feel like it belongs with its neighbors?
- [ ] Same typography scale (don't suddenly change heading sizes)
- [ ] Same spacing rhythm (consistent padding, margins)
- [ ] Same card/container styles (if adjacent screens use cards, match them)
- [ ] Same color semantics (accent means the same thing everywhere)
- [ ] Same interaction patterns (if swipe works elsewhere, it should work here)

## State Continuity

Does user context carry across screens?
- [ ] Selections persist when navigating back
- [ ] Scroll position is remembered (or meaningfully reset)
- [ ] Form data isn't lost on accidental navigation
- [ ] User sees feedback from their last action

## Pattern Consistency

Before creating a new pattern, check:
- [ ] Does an existing pattern in the codebase solve this?
- [ ] If you must diverge, can you justify WHY this case is different?
- [ ] Will users recognize this interaction from elsewhere in the app?

Reuse existing patterns unless explicitly justified to diverge.

## Dead End Prevention

Every screen must offer a forward action:
- [ ] Populated state: primary action is obvious
- [ ] Empty state: path to populate (not just "Nothing here")
- [ ] Error state: recovery action (not just "Something went wrong")
- [ ] Loading state: indication of progress or content preview
