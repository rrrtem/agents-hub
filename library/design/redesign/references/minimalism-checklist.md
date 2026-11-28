# Minimalism Checklist

Concrete pass/fail checks. Run through these BEFORE writing code.

## Element Justification
For EACH element in your design:
- [ ] Can you state its purpose in ONE sentence?
- [ ] If you removed it, would the user notice?
- [ ] Does it serve the PRIMARY goal or a secondary one?

If you can't justify it, remove it.

## Border Audit
- [ ] Count every border/divider in the design
- [ ] For each: can whitespace replace it?
- [ ] Are borders separating content or just adding visual noise?
- Target: replace 50%+ of borders with spacing

## Icon Audit
- [ ] Is each icon necessary, or decorating text that already communicates?
- [ ] Would removing the icon make the label unclear? (If not, remove the icon)
- [ ] Are icons consistent in style and weight?
- [ ] Are any icons redundant with adjacent text? (trash icon + "Delete" label = pick one)

## Color Count
- [ ] How many distinct colors appear on this screen?
- [ ] Target: 3 max for calm interface (neutral base + accent + one semantic)
- [ ] Does each color serve a distinct semantic purpose?
- [ ] Would removing any color break comprehension? (If not, it's decorative)

## Font Treatment Count
Count distinct combinations of (size + weight + color):
- [ ] Target: 4-5 max per screen
- [ ] Does each treatment serve a different hierarchical level?
- [ ] More than 5 = visual inconsistency, reduce

## Whitespace Check
- [ ] 16px+ between distinct content groups
- [ ] Consistent padding within card/container types
- [ ] Generous margins around primary content (don't crowd the edges)
- [ ] Does the layout breathe, or does it feel packed?

## Redundancy Check
- [ ] No information shown twice (header restating card title, label restating placeholder)
- [ ] No element communicating same meaning twice (icon + text + color all saying "error")
- [ ] No action available from multiple places on same screen unless intentional

## Container Audit
- [ ] Are cards necessary or is spacing sufficient?
- [ ] No nested containers (card inside card = always wrong)
- [ ] Flat structure preferred — containers add visual weight
