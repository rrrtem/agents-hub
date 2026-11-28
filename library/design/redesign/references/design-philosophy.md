# Design Philosophy

Universal design thinking principles. Apply these BEFORE any visual or code decisions.

## User-First Thinking

Start every design with three questions:
1. **WHO** is using this? (demographics, emotional state, tech comfort)
2. **WHERE** are they coming from? (previous screen, notification, cold start)
3. **WHAT** do they need to accomplish? (ONE primary goal)

The user's emotional state matters more than feature completeness. An overwhelmed parent needs calm; an organized planner needs efficiency. Design for the feeling, not just the function.

## Information Hierarchy

**The 3-Second Test:** Can a new user identify the primary content AND primary action within 3 seconds? If not, hierarchy is broken.

Rules:
- ONE thing is most important. Not two. Not three. One.
- Size, weight, and position communicate importance — not color or decoration
- If you squint at the screen and everything looks the same weight, nothing matters
- Secondary info supports primary — it never competes

## Decision Fatigue

Every choice costs the user cognitive energy. Reduce ruthlessly:
- Smart defaults over configuration ("we picked the best option for you")
- Progressive disclosure over everything-at-once
- One obvious action over multiple equal-weight buttons
- Assume intent from context instead of asking

## Progressive Disclosure

Show what's needed NOW. Hide what MIGHT be needed later.
- Level 1: Essential info + primary action (visible immediately)
- Level 2: Supporting details (one tap/click away)
- Level 3: Edge cases and settings (buried in menus, and that's fine)

## The Squint Test

Blur your vision (or step back from the screen). Can you still tell:
- What's the most important element?
- Where the primary action is?
- What the content groups are?

If equal weight = nothing matters. Hierarchy must be visible even when blurry.

## Typography as Architecture

Following Things 3 / Craft philosophy:
- Weight, size, and spacing carry the visual architecture — not color, icons, or borders
- A well-set heading with proper whitespace communicates more than any icon
- Limit to 4-5 distinct type treatments per screen (heading, subheading, body, caption, label)
- Consistent scale creates rhythm; inconsistent scale creates noise
