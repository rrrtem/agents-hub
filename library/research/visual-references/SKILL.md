---
name: visual-references
description: Use when the user asks for visual references, a moodboard, art direction, inspiration, or imagery for a brand, campaign, shoot, video, set, cover, exhibition or artwork, including right after a design-brief-research pass, and the bar is top-studio, culturally literate work rather than generic Pinterest results. Triggers include "референсы", "реф", "мудборд", "визуальные образы", "найди визуал", "art direction", "moodboard", "refs".
---

# Visual References

Find references the way a top studio art director does (Pentagram, Collins, M/M Paris, Bureau Borsche, Experimental Jetset, Studio Dumbar, A24 title teams, Wolfgang Tillmans-era i-D, Apartamento): authored work, cultural depth and one strong idea per image. The literal subject comes last.

## 0. Start from the brief research

This skill is the second step after `design-brief-research`. Choose the case that matches the conversation:

- **Brief research is already in the conversation or a file**: do not redo it. Take your inputs from it:
  - essence comes from §1, "what they actually buy";
  - directions come from §9, one board per direction, keeping their names;
  - anti-images come from the §8 clichés;
  - filters come from §6, imagery that must not be exploited and neighbouring brands;
  - search leads come from the §10 names and works.
  Then go to step 2.
- **A real brief with no research yet** (client, open call, test assignment): run `design-brief-research` first, then come back here.
- **Only a mood or theme** ("refs for slow luxury"): start at step 1.

## 1. Decode the brief into an inner image

Before searching, write down:
- **Essence**: the brief in one sentence, as a feeling or tension, not a topic.
- **3 inner images**: concrete metaphors that carry that feeling. Example: "slow luxury" becomes *dust in a sunbeam*, *a hand-mended sweater*, *a hotel corridor at 6am*.
- **Anti-image**: the obvious cliché to avoid. Example: gold, marble, slow-motion silk.

Search on the inner images and on authors. Search on the literal topic last.

## 2. Search across four layers

Cover at least three of these layers:

| Layer | What to look for |
|---|---|
| **Canon** | Art history, master photographers, film stills (cinematographers by name), architecture, fashion archives, record sleeves, type specimens |
| **Studio level** | Who solved a similar brief best. Search the studio or director by name, then their case studies |
| **Off-field** | Something from an unrelated field: scientific plates, botany, signage, manuals, folk craft, sports graphics, archive ephemera |
| **Taste graph** | Human curators: Are.na channels, Cosmos collections. Follow the person who made a good channel, not just the search hit |

Use the tools you have, in this order:
- **Are.na** (search and channel tools, plus `channelDigest` and `searchAndConnect`): search for the inner image, open the best channels, then follow those channels' owners and connections.
- **Cosmos** (`cosmos_search`, `cosmos_similar_elements`, `cosmos_conversational_search`): search, pick the strongest element, then chain `similar_elements` 2–3 times.
- **Museums** (`open-museum` `search_artworks` with a date filter, `art-mcp` `search_artworks` with V&A and Japan Search; query Japan Search in Japanese): use these for canon and off-field, rights-checked.
- **Web search fallback**: use `site:` filters on are.na, cosmos.so, itsnicethat.com, eyeondesign.aiga.org, fontsinuse.com, film-grab.com, letterformarchive.org, standardsmanual.com, magnumphotos.com, dezeen.com, archdaily.com, mubi.com.
- **Images**: when you can view images (`cosmos_view_images`, `get_artwork_image`, a browser), look at them before you keep them. Judge the picture, not the caption.

## 3. Keep a reference only if it passes the quality bar

Keep a reference only if **all** of these are true:
- **Authored**: you can name the author, studio or source, with a year where possible.
- **One idea**: a single strong decision (crop, light, gesture, type, colour) you can name in five words.
- **Not first-page**: it is not on the first screen of a generic image search, not a current trend cliché, and not stock, a mockup, a Dribbble shot or AI filler.
- **Tension**: something unexpected, ambiguous or slightly wrong in it.

## 4. Output: the board

When the project has a local workspace, save an image file for each selected reference in `<project root>/ref/` before delivering the board. Create `ref/` if needed, use recognizable filenames, and verify that the saved files open as images. Link the folder in the delivery and keep the source credits in the board. If a download is unavailable, name the affected reference and keep its source link.

Deliver 2–3 **directions**, each with 3–5 references, plus 1 wildcard:

```
### Direction name: inner image in one line
1. Title, Author, Year (source link, direct image link if available)
   Steal: <the specific thing: crop / light / palette / type / gesture / material>
   Serves: <the brief criterion or difficulty it answers, when brief research exists>
...
Wildcard: one off-field reference that reframes the brief, and why
```

End with a one-line note on rights for anything that might be used directly. Museum CC0 or public-domain works are safe to use; everything else is reference only.
