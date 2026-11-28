---
name: redesign
description: Use when rethinking or improving existing components, screens, or features. Forces audit-first approach — read existing code, diagnose root causes, propose changes before touching code.
---

Redesign existing UI through structured analysis. Starts from code, not blank canvas. Prevents blind rewrites by enforcing audit, diagnosis, and proposal before implementation.

**Key difference from `/design`:** design = blank canvas; redesign = existing code that needs improvement.

<HARD-GATE>
Do NOT modify any code until you have presented your diagnosis + proposal and the user has approved the direction. This applies to EVERY redesign regardless of perceived simplicity.
</HARD-GATE>

---

## Phase 1: AUDIT (read before changing)

### 1a. Read everything
- Read the target component/screen code **completely** (not just the part you think needs fixing)
- Read CLAUDE.md for design system, brand personality, users, aesthetic direction
- Read `references/design-philosophy.md` for universal design principles
- Read sibling/adjacent components for context (what sits next to this in the UI?)
- Check recent commits that touched this component (git log context)
- Check `docs/plans/` for any relevant decisions or design docs

### 1b. Identify what works
List specific things that are GOOD about the current implementation. These must be preserved.

### 1c. Identify specific problems
For each problem, provide **code evidence**:

```
PROBLEM: [description]
EVIDENCE: [file:line — what the code does]
PRINCIPLE VIOLATED: [which design principle from references/]
```

### 1d. Clarify ambiguous scope — one question at a time
If the redesign scope is unclear, ask clarifying questions **one at a time**. Prefer multiple-choice when possible. Do NOT batch questions.

### GATE
You must list **3+ specific problems with code evidence** before proceeding. If you can't find 3 problems, the component may not need redesigning — {{ask_instruction}} to confirm scope.

Vague complaints don't count:
- "It feels cluttered" — WHERE? Which elements?
- "The hierarchy is off" — WHAT should be primary? What's competing?
- "It could be simpler" — WHICH elements are unnecessary?

---

## Phase 2: DIAGNOSE (root cause, not symptoms)

For each problem identified in Phase 1, determine the root cause:

| Category | Symptoms | Root cause |
|----------|----------|-----------|
| **Structural** | Wrong hierarchy, competing elements | Primary content/action not defined |
| **Visual** | Too many colors, accent overuse | No accent budget, decoration over function |
| **Flow** | Dead ends, confusion, unexpected state | Component designed in isolation |
| **Scope** | Tries to do too much, feature creep | Multiple goals compressed into one view |
| **Consistency** | Doesn't match adjacent screens | Built without checking neighbors |

Reference `references/minimalism-checklist.md` — run the checklist against current code.
Reference `references/accent-and-color.md` — check accent budget and color semantics.

### For each problem, write:
```
PROBLEM: [from Phase 1]
ROOT CAUSE: [structural / visual / flow / scope / consistency]
WHY IT EXISTS: [likely reason — e.g., "built without empty state spec"]
```

---

## Phase 3: PROPOSE (design before implementing)

### 3a. Propose 2-3 approaches
Present redesign approaches with tradeoffs. Lead with your recommendation:

```
Approach A — Minimal fix (recommended): [targeted changes only]
Approach B — Moderate rework: [restructure problem areas]
Approach C — Rethink (if warranted): [broader redesign + justification]
```

### 3b. Specific solutions per approach
For the chosen approach, detail fixes for each diagnosed problem:

```
PROBLEM: [description]
FIX: [concrete change]
DESIGN PRINCIPLE: [from references/ that supports this]
```

### 3c. Layout sketch
Show proposed hierarchy in text/ASCII — NOT code:
```
BEFORE:                    AFTER:
[competing elements]  →    [clear primary]
[accent overuse]      →    [single accent CTA]
[no empty state]      →    [guided empty state]
```

### 3d. Blast radius
- What changes vs stays the same
- Which files/components are affected
- Does this break any existing patterns?

Reference `references/flow-integration.md` — check that proposed changes maintain visual and state continuity.

### GATE
Present your approaches to the user and get **explicit approval** before implementing. Present incrementally:
1. Problems found (Phase 1)
2. Root causes (Phase 2)
3. Proposed approaches with tradeoffs (Phase 3a)
4. What changes vs stays the same (Phase 3d)

---

## Phase 4: IMPLEMENT (surgical changes, not rewrites)

### Default: targeted changes
- Fix the diagnosed problems, preserve working patterns
- Use existing design tokens — never hardcode
- Use existing components from the codebase
- Maintain all existing states (don't lose functionality)

### Exception: full rewrite
Only if:
- 70%+ of the component needs changing
- The structure itself is the problem (not just styling)
- You explicitly state: "Full rewrite because: [reason]"

### Implementation rules
- Mobile-first
- Follow CLAUDE.md conventions
- Test all states: empty, loading, populated, error, edge cases
- Keep component flat — reduce nesting, don't add it

---

## Phase 5: COMPARE (before/after accountability)

Document what changed and why:

### Change log
For each change:
```
CHANGE: [what changed]
REASON: [which Phase 1 problem this solves]
PRINCIPLE: [design principle from references/]
```

### Verification
| Check | Result |
|-------|--------|
| Phase 1 problems solved? | [yes/no for each] |
| New problems introduced? | [list any] |
| Adjacent components still match? | [yes/no] |
| All states still work? | [empty, loading, populated, error] |
| Accent budget respected? | [count accent elements] |
| Typography hierarchy clear? | [squint test] |

### Follow-up suggestions
If issues remain: `/critique`, `/distill`, `/polish`

---

## Red Flags — STOP and Back Up

| Symptom | You skipped |
|---------|------------|
| Changing code without reading it fully | Phase 1 |
| "I'll just rewrite the whole thing" | Phase 1b (what works) |
| Fixing symptoms without root cause | Phase 2 |
| Implementing without confirming direction | Phase 3 gate |
| Breaking existing functionality | Phase 4 (maintain states) |
| Can't explain why a change was made | Phase 5 (accountability) |
| "It just looks better now" | Phase 5 (needs specific principle) |

---

## Anti-Pattern: The Blind Rewrite

The most common failure mode: reading 10 lines, deciding "this needs a rewrite," and producing something that:
- Loses existing functionality
- Doesn't match adjacent components
- Solves the wrong problem
- Introduces new hierarchy issues

## Anti-Pattern: "Too Simple to Need Analysis"

A color change, a spacing tweak, a font adjustment — all go through audit. "Simple" changes are where unexamined assumptions break adjacent components. The audit can be brief, but you MUST present diagnosis and get approval.

This skill exists to prevent both. Every phase gates the next. Trust the process.
